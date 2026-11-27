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
    "gemini-2.0-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3-flash"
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

    # Select random model from approved latest models pool
    model_candidate = random.choice(GEMINI_MODELS)
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_candidate}:generateContent?key={api_key}"
    headers = {
        "Content-Type": "application/json"
    }
    
    contents = [
        {
            "role": "user",
            "parts": [{"text": prompt}]
        }
    ]
    
    payload = {
        "contents": contents,
        "generationConfig": {
            "temperature": 0.8,
            "topP": 0.95,
            "maxOutputTokens": 2048
        }
    }
    
    if system_instruction:
        payload["systemInstruction"] = {
            "parts": [{"text": system_instruction}]
        }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    context = ssl._create_unverified_context()

    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            with urllib.request.urlopen(req, context=context, timeout=60) as response:
                res_body = response.read().decode("utf-8")
                res_json = json.loads(res_body)
                
                # Extract text
                candidates = res_json.get("candidates", [])
                if not candidates:
                    raise ValueError("No candidates returned from Gemini API")
                
                content = candidates[0].get("content", {})
                parts = content.get("parts", [])
                if not parts:
                    raise ValueError("No parts returned in candidate")
                
                generated_text = parts[0].get("text", "").strip()
                return generated_text
        except Exception as e:
            backoff_time = (2 ** attempt) * 3 + random.uniform(1, 3)
            print(f"Gemini API ({model_candidate}) attempt {attempt + 1}/{max_attempts} failed: {e}. Retrying in {backoff_time:.1f}s...")
            time.sleep(backoff_time)
            # On retry, try alternate model
            model_candidate = random.choice(GEMINI_MODELS)
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_candidate}:generateContent?key={api_key}"
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")

    raise RuntimeError("Failed to call Gemini API after maximum retry attempts.")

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
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    
    data = json.loads(cleaned)
    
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
