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


def get_affiliate_box(title, slug):
    is_marriage = any(k in title for k in ['結婚', '婚活', '入籍', 'プロポーズ', '婚約', 'お見合い']) or any(k in slug for k in ['marriage', 'wedding'])
    is_matching = any(k in title for k in ['マッチングアプリ', '出会い', 'ペアーズ', 'タップル', 'with', '婚活アプリ']) or any(k in slug for k in ['dating-app', 'matching', 'app-'])
    is_counsel = any(k in title for k in ['浮気', '不倫', '浮気疑惑', '信用できない', '疑ってしまう', '嫉妬', '束縛', '人間関係', 'モヤモヤ']) or any(k in slug for k in ['affair', 'cheating', 'trust-issues', 'jealousy'])
    is_fortune = any(k in title for k in ['復縁', '別れ', '未読無視', '既読スルー', '音信不通', '連絡が来ない', '彼の気持ち', '彼の本音', '脈あり', '脈なし', '冷めた', 'LINEが来ない', '片思い', '素っ気ない']) or any(k in slug for k in ['breakup', 'unrequited', 'silent-treatment', 'reconciliation', 'losing-interest'])

    if is_marriage:
        return """<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR 後悔しない結婚のために</span>
                    <span style="font-size: 0.75rem; color: #888;">無料パンフレット一括請求・年代別比較</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「そろそろ真剣に将来を考えたい」誠実なパートナーと出会うために</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    遠回りの恋愛に疲れてしまったり、結婚への温度差に悩んだりした時は、同じ熱量で真剣に向き合える環境に身を置くのが一番の近道。各大手の特徴やサポート内容を比べるところから始めましょう。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> 結婚相談所は「最後の手段」ではなく「時間を無駄にしないための賢い選択肢」。まずは自分に合う相談所のタイプを無料で知ることから始めてみてくださいね。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+3MZN4I+1PJA+2BCWEQ" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        「結婚相談所比較ネット」であなたにぴったりの相談所を無料診断・資料請求する →
                    </a>
                    <a href="marriage-agency-guide.html" style="text-align: center; font-size: 0.82rem; color: #888; text-decoration: underline; margin-top: 4px;">
                        ※ 30代からの結婚相談所の選び方・失敗しないポイント徹底解説はこちら
                    </a>
                </div>
            </div>"""
    elif is_matching:
        return """<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR 大人の真剣な出会いに</span>
                    <span style="font-size: 0.75rem; color: #888;">女性完全無料・本人確認徹底</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「価値観を共有できる人と出会いたい」穏やかな恋を育むマッチング</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    遊び目的の多いアプリに消耗していませんか？再婚活やシンママ支援、大人の真面目な恋愛を応援するプラットフォームなら、ありのままのあなたを理解してくれるパートナーに出会えます。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> 恋愛は「素の自分」でいられる相手と巡り合えるかがすべて。安心できる環境で、心通い合える出会いを探してみませんか。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+3HMQOI+3N2M+67C4I" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        真面目な大人の婚活・恋活アプリ「マリッシュ（marrish）」を無料で試してみる →
                    </a>
                </div>
            </div>"""
    elif is_counsel:
        return """<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR 心のモヤモヤを整理する</span>
                    <span style="font-size: 0.75rem; color: #888;">匿名相談OK・24時間受付</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「誰かにこの苦しさを聞いてほしい…」一人で抱え込んでいるあなたへ</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    パートナーへの不信感や言えない悩み、将来への漠然とした不安。親しい人には心配をかけたくない相談も、プロのカウンセラーに打ち明けることで、絡まった感情が少しずつほどけていきます。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> 自分の気持ちを言葉にするだけでも、心は軽くなるもの。チャットやメール感覚で気軽に相談できる窓口で、安心できる居場所を見つけてくださいね。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+33XRRM+2PEO+1BO6EQ" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        「ココナラ占い＆お悩み相談」で専門カウンセラーに気持ちを打ち明けてみる →
                    </a>
                </div>
            </div>"""
    elif is_fortune:
        return """<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR 一人で抱えきれない夜に</span>
                    <span style="font-size: 0.75rem; color: #888;">通話料無料・秘密厳守</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「彼の本音がどうしても知りたい…」答えが出ない恋に悩むあなたへ</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    どれだけ考えても分からない相手の気持ちや、復縁・片思いの進展タイミング。「誰にも言えない本音」を打ち明けて心の荷物を下ろすだけで、次に取るべき行動が澄んで見えてきます。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> 占いは未来を決めるものではなく「自分の本当の望みと相手の心理を整理する鏡」。初回クーポン等を賢く使って、深夜のモヤモヤをスッキリ解消してみてくださいね。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+2RFO2A+2PEO+BXYEA" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        今すぐ相談できる「ココナラ電話占い」で彼の心理を聞いてみる（初回特典あり） →
                    </a>
                    <a href="phone-fortune-guide.html" style="text-align: center; font-size: 0.82rem; color: #888; text-decoration: underline; margin-top: 4px;">
                        ※ 電話占いの失敗しない選び方・体験比較ガイドはこちら
                    </a>
                </div>
            </div>"""
    else:
        return """<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR 心のモヤモヤを整理する</span>
                    <span style="font-size: 0.75rem; color: #888;">匿名相談OK・24時間受付</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「誰かにこの苦しさを聞いてほしい…」一人で抱え込んでいるあなたへ</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    パートナーへの不信感や言えない悩み、将来への漠然とした不安。親しい人には心配をかけたくない相談も、プロのカウンセラーに打ち明けることで、絡まった感情が少しずつほどけていきます。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> 自分の気持ちを言葉にするだけでも、心は軽くなるもの。チャットやメール感覚で気軽に相談できる窓口で、安心できる居場所を見つけてくださいね。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+33XRRM+2PEO+1BO6EQ" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        「ココナラ占い＆お悩み相談」で専門カウンセラーに気持ちを打ち明けてみる →
                    </a>
                </div>
            </div>"""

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
