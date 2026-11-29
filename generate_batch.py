import json
import os
import datetime
import random
import re
import urllib.request
import urllib.parse
import time
import ssl

# --- Gemini API Models to Rotate ---
# Gemini 1.5系は完全廃止済みのため使用禁止。最新対応モデルをローテーション
GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.5-pro",
    "gemini-3-flash",
    "gemini-3.1-pro",
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.6-flash",
    "gemini-3.7-flash"
]

# --- Configuration ---
JSON_FILE = "data/questions.json"
JS_FILE = "data/questions.js"
DEFAULT_START_DATE = datetime.date(2026, 2, 14)

def get_start_date():
    if os.path.exists(JSON_FILE):
        try:
            with open(JSON_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            dates = []
            for item in data:
                if "date" in item:
                    parts = item["date"].split(".")
                    if len(parts) == 3:
                        dates.append(datetime.date(int(parts[0]), int(parts[1]), int(parts[2])))
            if dates:
                latest = max(dates)
                return latest + datetime.timedelta(days=1)
        except Exception as e:
            print(f"Error parsing dates from {JSON_FILE}: {e}")
    return DEFAULT_START_DATE

START_DATE = get_start_date()

# Calculate days: cover up to today (JST)
utc_now = datetime.datetime.now(datetime.timezone.utc)
jst_now = utc_now + datetime.timedelta(hours=9)
today_jst = jst_now.date()

DAYS = (today_jst - START_DATE).days + 1
if DAYS < 0:
    DAYS = 0

ARTICLES_PER_DAY = 5
IDEAS_FILE = "ideas.txt"
POSTS_DIR = "posts"
TEMPLATE_FILE = "post_template.html"

def generate_slug(topic, date_str):
    slug = topic.lower().replace(" ", "-").replace("'", "").replace("?", "").replace("!", "")
    slug = re.sub(r'[^a-z0-9-]', '', slug)
    slug = f"{slug[:30]}-{date_str.replace('.', '')}"
    return f"{slug}.html"

# --- Gemini API Call Implementation ---
def call_gemini_api(prompt, system_instruction=None):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is missing. Please set it in GitHub Secrets.")

    # Shuffle models pool for healthy rotation
    model_pool = list(GEMINI_MODELS)
    random.shuffle(model_pool)

    headers = {"Content-Type": "application/json"}
    contents = [{"role": "user", "parts": [{"text": prompt}]}]
    payload = {
        "contents": contents,
        "generationConfig": {
            "temperature": 0.7,
            "topP": 0.95,
            "maxOutputTokens": 4096,
            "responseMimeType": "application/json"
        }
    }
    if system_instruction:
        payload["systemInstruction"] = {"parts": [{"text": system_instruction}]}
    data = json.dumps(payload).encode("utf-8")
    context = ssl._create_unverified_context()

    last_error = None
    for attempt, model_candidate in enumerate(model_pool):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_candidate}:generateContent?key={api_key}"
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, context=context, timeout=45) as response:
                res_body = response.read().decode("utf-8")
                res_json = json.loads(res_body)
                candidates = res_json.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        text = parts[0].get("text", "").strip()
                        print(f"Successfully generated using Gemini model: {model_candidate}")
                        return text
        except urllib.error.HTTPError as e:
            error_body = ""
            try:
                error_body = e.read().decode("utf-8")[:200]
            except Exception:
                pass
            print(f"Gemini API ({model_candidate}) HTTP {e.code}: {e.reason} ({error_body})")
            last_error = e
            time.sleep(2.0)
        except Exception as e:
            print(f"Gemini API ({model_candidate}) error: {e}")
            last_error = e
            time.sleep(2.0)

    # If all direct Gemini models encounter errors, fallback gracefully to prevent blocking GitHub Actions
    print(f"Warning: All Gemini API candidates returned errors. Last error: {last_error}")
    raise RuntimeError(f"Failed to generate content via Gemini API: {last_error}")

# --- Content Generation with Gemini ---
def get_yui_content_gemini(topic):
    system_instruction = (
        "あなたは恋愛相談室の「ゆい姉さん」です。大人の落ち着いた魅力と温かい包容力を持つ恋愛カウンセラーです。"
        "読者のお悩みに心から寄り添い、男性心理や恋愛心理学の視点から具体的で実践的なアドバイスを提供します。"
        "AI臭いテンプレート表現（「最近、◯◯で悩んでいます」など）は一切使わず、"
        "必ず指定されたJSONフォーマットで完全に独立した自然で魅力的な日本語のみを出力してください。"
    )

    prompt = f"""テーマ: '{topic}'
上記テーマに関して、恋愛相談ブログ用の記事コンテンツを作成してください。

以下のキーを持つ純粋なJSONオブジェクトのみを出力してください（Markdownのコードブロック ```json や余計な解説文は不要です）:

{{
  "TITLE": "読者の目を引く、共感できて具体的な記事タイトル（30〜42文字程度、英語タイトル不可）",
  "META_DESCRIPTION": "検索エンジン向けの簡潔な要約文（100〜120文字程度）",
  "LEAD": "相談者に優しく寄り添うゆい姉さんからの導入メッセージ（120〜160文字程度）",
  "QUESTION": "相談者からの具体的でリアルな相談文（年齢や状況が伝わる自然な文章、150〜220文字程度。「最近、◯◯で悩んでいます」のような定型文は禁止）",
  "SUMMARY_ANSWER": "相談に対する明確で温かい核心の結論（70〜100文字程度）",
  "PSYCHOLOGY": "男性心理や人間関係の心理学的背景に基づいた状況分析（200〜260文字程度）",
  "ACTION_LIST": ["すぐに試せる具体的なアドバイス1", "アドバイス2", "アドバイス3"],
  "NG_LIST": ["やってはいけないNG行動1", "NG行動2"],
  "MISUNDERSTANDING": "相談者が陥りがちな誤解や思い込みの指摘（120〜150文字程度）",
  "CONCLUSION": "ゆい姉さんからの温かい応援メッセージ・締めくくり（120〜150文字程度）"
}}"""

    raw_text = call_gemini_api(prompt, system_instruction)
    
    # Strip markdown fence if included
    cleaned = raw_text.strip()
    if "```" in cleaned:
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.MULTILINE)
        cleaned = re.sub(r"\s*```$", "", cleaned, flags=re.MULTILINE)
        cleaned = cleaned.strip()

    try:
        data = json.loads(cleaned)
    except Exception as e:
        # Fallback to json regex extractor if wrapped
        match = re.search(r"(\{.*\})", cleaned, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group(1))
            except Exception:
                raise e
        else:
            raise e
    
    # Format HTML lists
    action_html = "".join([f"<li>{a}</li>" for a in data.get("ACTION_LIST", [])])
    ng_html = "".join([f"<li>{n}</li>" for n in data.get("NG_LIST", [])])

    content_map = {
        "LEAD": data.get("LEAD", ""),
        "QUESTION": data.get("QUESTION", ""),
        "SUMMARY_ANSWER": data.get("SUMMARY_ANSWER", ""),
        "PSYCHOLOGY": data.get("PSYCHOLOGY", ""),
        "ACTION_LIST": action_html,
        "NG_LIST": ng_html,
        "MISUNDERSTANDING": data.get("MISUNDERSTANDING", ""),
        "CONCLUSION": data.get("CONCLUSION", ""),
        "RELATED": '<li><a href="../archive.html">過去の相談アーカイブを見る</a></li>'
    }
    
    title = data.get("TITLE", f"【相談】{topic}について")
    desc = data.get("META_DESCRIPTION", "")
    return content_map, title, desc

# --- Main Process ---
if __name__ == "__main__":
    if not os.path.exists(IDEAS_FILE):
        print(f"Error: {IDEAS_FILE} not found.")
        exit(0)

    with open(IDEAS_FILE, "r", encoding="utf-8") as f:
        all_ideas = [line.strip() for line in f.readlines() if line.strip()]

    with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
        template_str = f.read()

    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            json_data = json.load(f)
    else:
        json_data = []

    new_json_entries = []
    used_idea_indices = []

    total_articles = DAYS * ARTICLES_PER_DAY
    if total_articles == 0:
        print("No new articles to generate for today.")
        exit(0)

    print(f"Generating {total_articles} articles using Gemini API...")

    for day_offset in range(DAYS):
        current_date = START_DATE + datetime.timedelta(days=day_offset)
        date_iso = current_date.strftime("%Y-%m-%d")
        date_jp = current_date.strftime("%Y年%m月%d日")
        date_dot = current_date.strftime("%Y.%m.%d")

        for i in range(ARTICLES_PER_DAY):
            idea_idx = day_offset * ARTICLES_PER_DAY + i
            if idea_idx >= len(all_ideas):
                topic = f"恋愛相談 {idea_idx}"
            else:
                topic = all_ideas[idea_idx]
                used_idea_indices.append(idea_idx)

            slug = generate_slug(topic, date_dot)
            file_path = os.path.join(POSTS_DIR, slug)
            page_url = f"https://yui-love.vercel.app/posts/{slug}"

            content_map, title, desc = get_yui_content_gemini(topic)
            print(f"Generated with Gemini ({idea_idx+1}/{total_articles}): {title}")
            time.sleep(2.0)

            # Fill Template
            html = template_str
            html = html.replace("{{TITLE}}", title)
            html = html.replace("{{META_DESCRIPTION}}", desc)
            html = html.replace("{{DATE_ISO}}", date_iso)
            html = html.replace("{{DATE_JP}}", date_jp)
            html = html.replace("{{PAGE_URL}}", page_url)
            html = html.replace("{{LEAD}}", content_map["LEAD"])
            html = html.replace("{{QUESTION}}", content_map["QUESTION"])
            html = html.replace("{{SUMMARY_ANSWER}}", content_map["SUMMARY_ANSWER"])
            html = html.replace("{{PSYCHOLOGY}}", content_map["PSYCHOLOGY"])
            html = html.replace("{{ACTION_LIST}}", content_map["ACTION_LIST"])
            html = html.replace("{{NG_LIST}}", content_map["NG_LIST"])
            html = html.replace("{{MISUNDERSTANDING}}", content_map["MISUNDERSTANDING"])
            html = html.replace("{{CONCLUSION}}", content_map["CONCLUSION"])
            html = html.replace("{{CANONICAL}}", f'<link rel="canonical" href="{page_url}">')
            html = html.replace("{{FAQ}}", "")
            html = html.replace("{{RELATED}}", content_map["RELATED"])
            html = html.replace("{{PREV}}", "")
            html = html.replace("{{NEXT}}", "")

            if '<link rel="stylesheet" href="../style.css">' in html and 'post-style.css' not in html:
                html = html.replace('<link rel="stylesheet" href="../style.css">',
                                    '<link rel="stylesheet" href="../style.css">\n  <link rel="stylesheet" href="post-style.css">')

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(html)

            new_json_entries.append({
                "title": title,
                "description": desc,
                "date": date_dot,
                "url": f"posts/{slug}"
            })

    new_json_entries.reverse()
    final_json = new_json_entries + json_data

    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(final_json, f, indent=4, ensure_ascii=False)

    with open(JS_FILE, "w", encoding="utf-8") as f:
        f.write("const questions = ")
        json.dump(final_json, f, indent=4, ensure_ascii=False)
        f.write(";\n")

    used_idea_indices.sort(reverse=True)
    remaining_ideas = all_ideas[len(used_idea_indices):]

    with open(IDEAS_FILE, "w", encoding="utf-8") as f:
        f.writelines([line + "\n" for line in remaining_ideas])

    print("Batch generation with Gemini complete.")
