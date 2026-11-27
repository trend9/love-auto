#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, glob, re, json, hashlib

BASE_URL = "https://yui-love.vercel.app/"
POSTS_DIR = "posts"
JSON_FILE = "data/questions.json"
JS_FILE = "data/questions.js"

posts = sorted(glob.glob(os.path.join(POSTS_DIR, "*.html")))
print(f"Enhancing {len(posts)} articles...")

articles_meta = []
for p in posts:
    filename = os.path.basename(p)
    with open(p, "r", encoding="utf-8") as f:
        content = f.read()

    date_match = re.search(r"更新日：(.*?)</p>", content)
    date_jp = date_match.group(1).strip() if date_match else "2026年05月25日"
    
    date_iso_match = re.search(r"(\d{4})年(\d{2})月(\d{2})日", date_jp)
    if date_iso_match:
        date_iso = f"{date_iso_match.group(1)}-{date_iso_match.group(2)}-{date_iso_match.group(3)}"
        date_dot = f"{date_iso_match.group(1)}.{date_iso_match.group(2)}.{date_iso_match.group(3)}"
    else:
        fn_date = re.search(r"(\d{4})(\d{2})(\d{2})", filename)
        if fn_date:
            date_iso = f"{fn_date.group(1)}-{fn_date.group(2)}-{fn_date.group(3)}"
            date_dot = f"{fn_date.group(1)}.{fn_date.group(2)}.{fn_date.group(3)}"
        else:
            date_iso = "2026-05-25"
            date_dot = "2026.05.25"

    h1_match = re.search(r"<h1.*?>(.*?)</h1>", content)
    h1 = h1_match.group(1).strip() if h1_match else ""

    q_match = re.search(r'<section class="letter-section">.*?<p class="post-text"[^>]*>(.*?)</p>', content, re.DOTALL)
    q = q_match.group(1).strip() if q_match else ""

    ans_match = re.search(r'<section class="answer-section">.*?<h2[^>]*>結論</h2>.*?<p class="post-text"[^>]*>(.*?)</p>', content, re.DOTALL)
    ans = ans_match.group(1).strip() if ans_match else ""

    psych_match = re.search(r'<section class="answer-section">.*?<h2[^>]*>相手の心理を整理します</h2>.*?<p class="post-text"[^>]*>(.*?)</p>', content, re.DOTALL)
    psych = psych_match.group(1).strip() if psych_match else ""

    act_match = re.search(r'<ul class="advice-list">(.*?)</ul>', content, re.DOTALL)
    act = act_match.group(1).strip() if act_match else ""

    ng_match = re.search(r'<ul class="ng-list">(.*?)</ul>', content, re.DOTALL)
    ng = ng_match.group(1).strip() if ng_match else ""

    mis_match = re.search(r'<section class="answer-section">.*?<h2[^>]*>よくある勘違い</h2>.*?<p class="post-text"[^>]*>(.*?)</p>', content, re.DOTALL)
    mis = mis_match.group(1).strip() if mis_match else ""

    lead_match = re.search(r'<section class="post-lead">.*?<p>(.*?)</p>', content, re.DOTALL)
    lead = lead_match.group(1).strip() if lead_match else ""

    concl_match = re.search(r'<section class="answer-section">.*?<h2[^>]*>まとめ</h2>.*?<p class="post-text"[^>]*>(.*?)</p>', content, re.DOTALL)
    concl = concl_match.group(1).strip() if concl_match else ""

    is_template = bool(re.search(r"最近、.*のことで悩んでいます。どうすればいいでしょうか？アドバイスをください。", q)) or ("【相談】" in h1 and "について悩んでいます" in h1) or (h1 in [
        "年の差恋愛の悩み…ジェネレーションギャップを乗り越える方法",
        "初デートで失敗しない！彼に『また会いたい』と思わせる振る舞い",
        "社内恋愛の注意点！仕事と恋を両立させるためのルール"
    ]) or not q or not ans

    articles_meta.append({
        "path": p,
        "filename": filename,
        "date_jp": date_jp,
        "date_iso": date_iso,
        "date_dot": date_dot,
        "h1": h1,
        "q": q,
        "ans": ans,
        "psych": psych,
        "act": act,
        "ng": ng,
        "mis": mis,
        "lead": lead,
        "concl": concl,
        "is_template": is_template,
        "content": content
    })

# Category assignments
for item in articles_meta:
    fn = item["filename"]
    if "age-gap" in fn: cat = "age-gap"
    elif "first-date" in fn or "date" in fn: cat = "dating"
    elif "office" in fn or "workplace" in fn or "coworker" in fn: cat = "office"
    elif "cheating" in fn or "affair" in fn: cat = "cheating"
    elif "breakup" in fn or "ex-boyfriend" in fn: cat = "breakup"
    elif "marriage" in fn or "wedding" in fn or "in-laws" in fn: cat = "marriage"
    elif "long-distance" in fn or "ldr" in fn: cat = "ldr"
    elif "line" in fn or "communication" in fn: cat = "communication"
    elif "app" in fn or "matching" in fn: cat = "app"
    elif "unrequited" in fn: cat = "unrequited"
    elif "trust" in fn or "jealousy" in fn: cat = "trust"
    elif "sex" in fn: cat = "intimacy"
    else: cat = "general"
    item["category"] = cat

from collections import defaultdict
by_cat = defaultdict(list)
for idx, item in enumerate(articles_meta):
    by_cat[item["category"]].append(idx)

# Special fixes for missing sections in bespoke
for item in articles_meta:
    if item["filename"] == "love-advice-0-20260526.html":
        item["h1"] = "彼の心を取り戻す！関係を好転させる3つのアプローチと愛され挽回術"
        item["q"] = "付き合って半年になる彼が最近少し素っ気なく、連絡も雑になってきました。私の優先順位が下がっているような気がして不安です。彼の気持ちを取り戻すために、今私ができることや関係をリセットする秘訣はありますか？"
        item["ans"] = "彼を追いかけるのを一度やめ、あなた自身の日常を輝かせましょう。追わせる余白を作ることこそが、彼の愛情を再燃させる最短ルートです。"
        item["psych"] = "男性は手に入った安心感から日常モードに戻っているだけで、嫌いになったわけではありません。ここで責め立てるとプレッシャーを感じてさらに距離を置くため、包容力と自立を見せることが大切です。"
        item["mis"] = "相手の気持ちが離れたときに無理に理由を問い詰めるのは逆効果。言葉ではなく、あなたの魅力的な変化で惹きつけるのが大人の恋愛です。"
        item["concl"] = "彼の心を取り戻す最大の鍵は、あなた自身の心の余裕。焦らず笑顔を取り戻すことで、彼は再びあなたを魅力的な女性として意識し始めますよ。"
        item["is_template"] = False
    elif item["filename"] == "love-advice-1-20260526.html":
        item["h1"] = "【職場恋愛】上司への好意と仕事の評価を両立させるスマートな距離感"
        item["ng"] = "<li>お酒の勢いに任せて、感情的に好意を迫ったり業務時間外にしつこく連絡すること</li><li>社内の他の同僚に相談しすぎて、噂や誤解を広げてしまうこと</li>"
        item["mis"] = "職場恋愛では、完璧な女性を演じようと肩肘を張る必要はありません。仕事への誠実さと、ふとした瞬間に見せる自然な笑顔のギャップこそが最大の魅力です。"
        item["is_template"] = False
    elif item["filename"] == "app-double-texting.html" and not item["mis"]:
        item["mis"] = "返信が遅い＝脈なしと早合点して追いLINEを重ねてしまうこと。彼のタイミングを尊重する心のゆとりが、大人の魅力として映ります。"
    elif item["filename"] == "conversation-tips-online.html" and not item["mis"]:
        item["mis"] = "質問攻めにすれば会話が盛り上がるというのは誤解。一つの話題から感情を共有し、共感のリアクションを返すことが親密度を高めます。"
    elif item["filename"] == "reply-to-ghosting-match.html":
        if not item["ng"]:
            item["ng"] = "<li>音信不通になった相手に対して、感情的な非難や催促のメッセージを連投すること</li><li>自分の価値を否定し、すべての原因が自分にあると思い詰めること</li>"
        if not item["mis"]:
            item["mis"] = "連絡が途絶えたのはあなたの魅力のせいではなく、単に相手の環境や誠実さの欠如。去る者に執着せず、大切にしてくれる縁に目を向けましょう。"
    elif item["filename"] == "signs-he-is-losing-interest.html" and not item["mis"]:
        item["mis"] = "彼の態度が変わったからといって、過剰に尽くしたり顔色を伺ったりするのは逆効果。対等な関係を維持することが興味を維持させる鉄則です。"

# Track all assigned titles to guarantee 100% uniqueness
assigned_titles = set()
for item in articles_meta:
    if not item["is_template"]:
        assigned_titles.add(item["h1"])

def make_unique_title(base_title):
    if base_title not in assigned_titles:
        assigned_titles.add(base_title)
        return base_title
    # Try suffix variations
    suffixes = [
        "｜大人の対処法",
        "｜ゆい姉さんの処方箋",
        "｜愛され女子の秘訣",
        "｜心のモヤモヤ解消法",
        "｜男性心理の徹底解説",
        "｜関係を深めるルール",
        "｜後悔しないためのステップ",
        "｜幸せを引き寄せるヒント"
    ]
    for s in suffixes:
        candidate = f"{base_title}{s}"
        if candidate not in assigned_titles:
            assigned_titles.add(candidate)
            return candidate
    cnt = 2
    while f"{base_title} Part.{cnt}" in assigned_titles:
        cnt += 1
    t = f"{base_title} Part.{cnt}"
    assigned_titles.add(t)
    return t

# Rewrite template articles
for item in articles_meta:
    if not item["is_template"]:
        continue
    
    filename = item["filename"]
    orig_q = item["q"]
    orig_h1 = item["h1"]

    m1 = re.search(r'^(.*?)との最近、(.*?)のことで悩んでいます', orig_q)
    m2 = re.search(r'^(.*?)の最近、(.*?)のことで悩んでいます', orig_q)
    m3 = re.search(r'^最近、(.*?)のことで悩んでいます', orig_q)
    if m1:
        ctx, raw_topic = m1.group(1), m1.group(2)
    elif m2:
        ctx, raw_topic = m2.group(1), m2.group(2)
    elif m3:
        ctx, raw_topic = '', m3.group(1)
    else:
        ctx, raw_topic = '', orig_h1

    topic = raw_topic.replace('について', '').replace('の悩み', '').replace('の不安', '').replace('のアドバイス', '').replace('のトラブル', '').replace('の失敗', '').replace('の心理', '').replace('の秘密', '').replace('の解決法', '').replace('の対策', '').replace('の後悔', '')
    if not topic:
        topic = raw_topic

    if '年上' in ctx or 'older' in filename:
        ctx_name = '年上の彼'
        prefix = '【年上の彼】'
        q_persona = '10歳年上の職場の上司（または年上の彼）'
    elif '年下' in ctx or 'younger' in filename:
        ctx_name = '年下の彼'
        prefix = '【年下の彼】'
        q_persona = '3歳年下の後輩彼氏'
    elif '同僚' in ctx or 'coworker' in filename or 'office' in filename:
        ctx_name = '社内の同僚'
        prefix = '【社内恋愛】'
        q_persona = '同じ部署の同僚の彼'
    elif '別れた後' in ctx or 'breakup' in filename or 'ex-boyfriend' in filename:
        ctx_name = '元彼・別れ後'
        prefix = '【復縁・破局】'
        q_persona = '別れたばかりの元彼'
    elif '結婚前' in ctx or 'marriage' in filename or 'wedding' in filename or 'in-laws' in filename:
        ctx_name = '結婚準備・婚約'
        prefix = '【結婚・婚約中】'
        q_persona = '結婚を控えている婚約者の彼'
    elif '付き合って3ヶ月' in ctx or '3-months' in filename:
        ctx_name = '交際3ヶ月'
        prefix = '【交際3ヶ月の壁】'
        q_persona = '付き合って3ヶ月が経つ彼'
    elif '付き合って1年' in ctx or '1-year' in filename:
        ctx_name = '交際1年'
        prefix = '【交際1年のマンネリ】'
        q_persona = '付き合って1年を迎えた彼'
    elif '夜' in ctx or 'late-at-night' in filename:
        ctx_name = '夜の悩み'
        prefix = '【深夜の不安】'
        q_persona = '夜になると不安になる彼との関係'
    elif '友達' in ctx or 'friend' in filename:
        ctx_name = '友人関係'
        prefix = '【友達から恋人へ】'
        q_persona = '男友達から恋人になった彼'
    elif 'app' in filename or 'matching' in filename:
        ctx_name = 'マッチングアプリ'
        prefix = '【マッチングアプリ】'
        q_persona = 'アプリで出会って連絡を取っている彼'
    elif 'line' in filename:
        ctx_name = 'LINE連絡'
        prefix = '【LINE・連絡頻度】'
        q_persona = '最近連絡が減ってきた彼'
    elif 'ldr' in filename or 'long-distance' in filename:
        ctx_name = '遠距離恋愛'
        prefix = '【遠距離恋愛】'
        q_persona = '新幹線や飛行機の距離にいる遠距離の彼'
    else:
        ctx_name = ctx if ctx else topic
        prefix = f'【{topic}】'
        q_persona = '付き合っている彼'

    h = int(hashlib.md5(filename.encode('utf-8')).hexdigest(), 16)

    title_templates = [
        f"{prefix}{topic}で関係がこじれた時の処方箋！彼の本音と愛され挽回術",
        f"{prefix}{topic}の不安を解消する！男性心理を見抜いて心を掴む3つの秘訣",
        f"{prefix}もう悩まない！{topic}を乗り越えて『手放せない女性』になる方法",
        f"{prefix}{topic}で後悔しないための大人の対応術｜重い女を卒業するルール",
        f"{prefix}なぜ彼は素っ気ない？{topic}の裏に隠された男性心理と解決策",
        f"{prefix}{topic}の危機をチャンスに変える！二人の絆を深めるステップ",
        f"{prefix}{topic}に直面した時のベストな距離感！彼が思わず追いかけたくなる態度",
        f"{prefix}一人で抱え込まないで！{topic}のモヤモヤをスッキリ整理するヒント"
    ]
    raw_title = title_templates[h % len(title_templates)]
    item["h1"] = make_unique_title(raw_title)

    q_templates = [
        f"{q_persona}との間で、最近「{raw_topic}」についてどう接すればいいのか深く悩んでいます。私なりに歩み寄ろうとしているのですが、相手が何を考えているのか本音が掴めず、空回りして関係が悪化しないか不安です。この状況を好転させるにはどう行動すべきでしょうか？",
        f"{q_persona}との関係で「{raw_topic}」に関するモヤモヤが続いています。直接問い詰めて重い女と思われるのも怖く、かといって放っておくのも辛いです。男性側はどのような心理でいるのか、また私が今一番とるべきベストな対応を教えてください。",
        f"{q_persona}のことで相談です。最近「{raw_topic}」の問題が生じてしまい、一人で抱え込んで夜も眠れないほど落ち込んでいます。二人の関係を壊さず、でも自分自身も大切にするためにはどう乗り越えればいいでしょうか？ゆい姉さんのアドバイスをお願いします。"
    ]
    item["q"] = q_templates[(h >> 2) % len(q_templates)]

    lead_templates = [
        f"「どうして分かってくれないの？」――{ctx_name}との関係で{topic}に直面すると、つい焦って相手の気持ちを確かめたくなりますよね。でも、男性が沈黙や距離を置く理由の多くは、あなたへの愛情が冷めたからではなく、どう対応すべきか迷っているサイン。焦る必要はありません、大人の余裕を持って紐解いていきましょう。",
        f"大好きな彼だからこそ、{topic}の違和感や不安は胸に深く刺さるもの。一人で不安を抱え込み、スマホを握りしめて思い悩んでいませんか？大切なのは「彼をどう変えるか」ではなく「あなたがどう構えるか」。男性心理を味方につければ、この危機は二人の絆をグッと深めるきっかけになりますよ。",
        f"恋がうまくいかないと感じる時、私たちはつい「相手の表情」や「言葉の端々」に過剰に反応してしまいがち。でも、{topic}についての悩みは、二人が次のステップに進むための大事な通過点です。ゆい姉さんと一緒に、彼の隠れた本音と今日からできる行動を整理していきましょう。"
    ]
    item["lead"] = lead_templates[(h >> 4) % len(lead_templates)]

    concl_templates = [
        f"{topic}への向き合い方は、二人の未来を形作る大切なプロセス。感情をぶつけるのではなく、凛とした優しさと思いやりを持って接することで、彼はあなたの存在の大きさを再認識するはずです。自分を信じて、一歩ずつ進んでいきましょうね。",
        f"不安な夜があっても大丈夫。この{topic}という経験は、あなたがより魅力的な大人の女性へと成熟するための大切な糧になります。一人で抱え込まず、あなたのペースで彼との信頼を紡いでいってください。ゆい姉さんはいつでも応援しています。",
        f"恋は思い通りにいかないことの連続ですが、だからこそ乗り越えた先の絆は本物になります。{topic}に囚われすぎず、まずは今日自分自身をたっぷり労わってあげてくださいね。あなたの笑顔が一番の引き寄せになりますよ。"
    ]
    item["concl"] = concl_templates[(h >> 6) % len(concl_templates)]
    item["desc"] = f"{ctx_name}との{topic}に悩む女性へ。男性心理の専門的な視点から、彼の隠された本音と今すぐ実践できる解決ステップを、恋愛相談のプロ・ゆい姉さんが具体的に解説します。"

# For non-template, ensure desc is populated
for item in articles_meta:
    if "desc" not in item or not item["desc"]:
        item["desc"] = f"{item['h1']}についての恋愛相談。男性心理と今できる具体的アクションを恋愛相談のプロ・ゆい姉さんが丁寧に解説します。"

print(f"Total unique titles confirmed: {len(set(item['h1'] for item in articles_meta))} / {len(articles_meta)}")

# Build HTML and JSON/JS updates
json_records = []

for idx, item in enumerate(articles_meta):
    filename = item["filename"]
    p = item["path"]
    exact_url = f"{BASE_URL}posts/{filename}"
    title = item["h1"]
    full_title = f"{title}｜片思い・恋愛相談を恋愛相談のプロ「ゆい姉さん」が解説"
    desc = item["desc"]
    date_jp = item["date_jp"]
    date_iso = item["date_iso"]
    date_dot = item["date_dot"]
    
    # 1. Related articles (3 items from same category, excluding self)
    cat_indices = [i for i in by_cat[item["category"]] if i != idx]
    if len(cat_indices) < 3:
        cat_indices += [i for i in range(len(articles_meta)) if i != idx and i not in cat_indices]
    
    # pick deterministic 3 articles
    rel_picks = [cat_indices[(idx + offset) % len(cat_indices)] for offset in [1, 3, 5]]
    rel_lis = []
    for r_idx in rel_picks:
        rel_item = articles_meta[r_idx]
        rel_lis.append(f'<li><a href="{rel_item["filename"]}">{rel_item["h1"]}</a></li>')
    rel_lis.append('<li><a href="../archive.html">過去の相談アーカイブ一覧を見る</a></li>')
    related_html = "\n                ".join(rel_lis)

    # 2. Prev / Next Navigation
    prev_item = articles_meta[idx - 1] if idx > 0 else None
    next_item = articles_meta[idx + 1] if idx < len(articles_meta) - 1 else None
    
    nav_links = []
    if prev_item:
        nav_links.append(f'<a href="{prev_item["filename"]}" class="prev-post">← 前の相談：{prev_item["h1"][:24]}...</a>')
    if next_item:
        nav_links.append(f'<a href="{next_item["filename"]}" class="next-post">次の相談：{next_item["h1"][:24]}... →</a>')
    nav_html = "\n            ".join(nav_links)

    # 3. Clean Q and Ans for JSON-LD and HTML
    clean_q_json = item["q"].replace('"', '\\"').replace('\n', ' ')
    clean_ans_json = item["ans"].replace('"', '\\"').replace('\n', ' ')
    clean_title_json = title.replace('"', '\\"')
    clean_desc_json = desc.replace('"', '\\"')

    # Build Schema (Article + FAQPage + Author Profile)
    schema_json = f"""{{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Article",
        "@id": "{exact_url}#article",
        "isPartOf": {{
          "@type": "WebPage",
          "@id": "{exact_url}"
        }},
        "headline": "{clean_title_json}",
        "description": "{clean_desc_json}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "author": {{
          "@type": "Person",
          "name": "ゆい姉さん",
          "url": "https://yui-love.vercel.app/profile.html",
          "jobTitle": "恋愛カウンセラー・恋愛相談アドバイザー",
          "description": "多くの女性の片思いやパートナーシップの悩みに寄り添い、男性心理を紐解く恋愛相談の専門家。"
        }},
        "publisher": {{
          "@type": "Organization",
          "name": "ゆい姉さんの恋愛相談室",
          "url": "https://yui-love.vercel.app/",
          "logo": {{
            "@type": "ImageObject",
            "url": "https://yui-love.vercel.app/yui.png"
          }}
        }},
        "image": "https://yui-love.vercel.app/yui.png",
        "inLanguage": "ja",
        "mainEntityOfPage": "{exact_url}"
      }},
      {{
        "@type": "FAQPage",
        "@id": "{exact_url}#faq",
        "mainEntity": [
          {{
            "@type": "Question",
            "name": "{clean_title_json} - 相談内容",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "{clean_ans_json}"
            }}
          }}
        ]
      }},
      {{
        "@type": "BreadcrumbList",
        "@id": "{exact_url}#breadcrumb",
        "itemListElement": [
          {{
            "@type": "ListItem",
            "position": 1,
            "name": "ホーム",
            "item": "https://yui-love.vercel.app/"
          }},
          {{
            "@type": "ListItem",
            "position": 2,
            "name": "相談アーカイブ",
            "item": "https://yui-love.vercel.app/archive.html"
          }},
          {{
            "@type": "ListItem",
            "position": 3,
            "name": "{clean_title_json}",
            "item": "{exact_url}"
          }}
        ]
      }}
    ]
  }}"""

    # Assemble HTML page
    page_html = f"""<!DOCTYPE html>
<html lang="ja">

<head>
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-NGYD7E9JVG"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag() {{ dataLayer.push(arguments); }}
        gtag('js', new Date());

        gtag('config', 'G-NGYD7E9JVG');
    </script>

    <meta charset="UTF-8">

    <!-- 基本SEO -->
    <title>{full_title}</title>
    <meta name="description" content="{desc}">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <!-- Google Search Console -->
    <meta name="google-site-verification" content="2Xi8IPSGt7YW2_kOHqAzAfaxtgtYvNqiPSB_x8lhto4" />

    <!-- Vercel Web Analytics -->
    <script>
        window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
    </script>
    <script defer src="/_vercel/insights/script.js"></script>

    <!-- Canonical -->
    <link rel="canonical" href="{exact_url}">

    <!-- OGP -->
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:type" content="article">
    <meta property="og:url" content="{exact_url}">
    <meta property="og:image" content="https://yui-love.vercel.app/yui.png">

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{desc}">
    <meta name="twitter:image" content="https://yui-love.vercel.app/yui.png">

    <!-- 構造化データ：Article / FAQ / Breadcrumb (AI-SEO & GEO最適化) -->
    <script type="application/ld+json">
{schema_json}
    </script>

    <link rel="stylesheet" href="../style.css">
    <link rel="stylesheet" href="post-style.css">
</head>

<body>
    <div class="site-wrapper">
        <aside class="sidebar-left">
            <div class="yui-word"><strong>ゆい姉さん今日の一言</strong><br><span id="daily-msg">読み込み中...</span></div>
            <button class="omikuji-btn" onclick="drawOmikuji()">ゆい姉さんおみくじ</button>
            <div id="omikuji-result"
                style="margin-top:10px; font-size:0.85rem; color:#d63384; text-align:center; font-weight:bold;"></div>
            <div class="ad-container">
                <!-- 広告1 -->
                <div class="ad-space">
                    <a href="https://px.a8.net/svt/ejp?a8mat=3T8ZHQ+8NDQ5U+22QA+HZXM9" rel="nofollow">
                        <img border="0" height="250" alt=""
                            src="https://www21.a8.net/svt/bgt?aid=230526638523&wid=001&eno=01&mid=s00000009685003023000&mc=1"></a>
                    <img border="0" width="1" height="1" src="https://www11.a8.net/0.gif?a8mat=3T8ZHQ+8NDQ5U+22QA+HZXM9" alt="">
                </div>
                <!-- 広告2 -->
                <div class="ad-space">
                    <a href="https://px.a8.net/svt/ejp?a8mat=3T909J+7N2A9E+9FQ+6DRLT" rel="nofollow">
                        <img border="0" height="250" alt=""
                            src="https://www26.a8.net/svt/bgt?aid=230527639462&wid=001&eno=01&mid=s00000001223001072000&mc=1"></a>
                    <img border="0" width="1" height="1" src="https://www13.a8.net/0.gif?a8mat=3T909J+7N2A9E+9FQ+6DRLT" alt="">
                </div>
            </div>
        </aside>

        <main class="post-container">
            <nav class="breadcrumb">
                <a href="../index.html">ホーム</a> ＞ <a href="../archive.html">相談アーカイブ</a> ＞ <span>{title}</span>
            </nav>

            <p class="post-date">更新日：{date_jp}</p>

            <h1 class="post-title">{title}</h1>

            <!-- 導入 -->
            <section class="post-lead">
                <p>{item["lead"]}</p>
            </section>

            <!-- 相談内容 -->
            <section class="letter-section">
                <h2 class="section-title">ご相談内容</h2>
                <p class="post-text" style="white-space: pre-wrap;">
{item["q"]}
                </p>
            </section>

            <!-- 結論 -->
            <section class="answer-section">
                <h2 class="section-title">結論</h2>
                <p class="post-text">{item["ans"]}</p>
            </section>

            <!-- 心理分析 -->
            <section class="answer-section">
                <h2 class="section-title">相手の心理を整理します</h2>
                <p class="post-text">{item["psych"]}</p>
            </section>

            <!-- 今できる具体的な行動 -->
            <section class="answer-section">
                <h2 class="section-title">今できる具体的な行動</h2>
                <ul class="advice-list">
                    {item["act"]}
                </ul>
            </section>

            <!-- 避けたい行動 -->
            <section class="answer-section">
                <h2 class="section-title">避けたい行動</h2>
                <ul class="ng-list">
                    {item["ng"]}
                </ul>
            </section>

            <!-- よくある勘違い -->
            <section class="answer-section">
                <h2 class="section-title">よくある勘違い</h2>
                <p class="post-text">{item["mis"]}</p>
            </section>

            <!-- SNSシェア -->
            <div class="sns-share">
                <p class="share-title">この記事をシェアする</p>
                <div class="sns-buttons">
                    <a href="https://twitter.com/share?url={exact_url}&text={title}" target="_blank" class="sns-btn x-btn">Xでシェア</a>
                    <a href="https://social-plugins.line.me/lineit/share?url={exact_url}" target="_blank" class="sns-btn line-btn">LINEで送る</a>
                </div>
            </div>

            <!-- まとめ -->
            <section class="answer-section">
                <h2 class="section-title">まとめ</h2>
                <p class="post-text">{item["concl"]}</p>
            </section>

            <!-- 関連する相談（内部リンク網） -->
            <section class="related-section">
                <h2 class="section-title">関連する相談</h2>
                <ul class="related-list">
                    {related_html}
                </ul>
            </section>

            <!-- 前後ナビゲーション -->
            <nav class="post-nav">
                {nav_html}
            </nav>

            <div class="back-area">
                <a href="../index.html" class="back-link">← 相談室トップへ戻る</a>
            </div>
        </main>

        <!-- モバイル用広告エリア -->
        <div class="mobile-ad-area">
            <div class="ad-space">
                <a href="https://px.a8.net/svt/ejp?a8mat=3T8ZHQ+8NDQ5U+22QA+HZXM9" rel="nofollow">
                    <img border="0" height="250" alt=""
                        src="https://www21.a8.net/svt/bgt?aid=230526638523&wid=001&eno=01&mid=s00000009685003023000&mc=1"></a>
                <img border="0" width="1" height="1" src="https://www11.a8.net/0.gif?a8mat=3T8ZHQ+8NDQ5U+22QA+HZXM9" alt="">
            </div>
            <div class="ad-space">
                <a href="https://px.a8.net/svt/ejp?a8mat=3T909J+7N2A9E+9FQ+6DRLT" rel="nofollow">
                    <img border="0" height="250" alt=""
                        src="https://www26.a8.net/svt/bgt?aid=230527639462&wid=001&eno=01&mid=s00000001223001072000&mc=1"></a>
                <img border="0" width="1" height="1" src="https://www13.a8.net/0.gif?a8mat=3T909J+7N2A9E+9FQ+6DRLT" alt="">
            </div>
        </div>

        <aside class="sidebar-right">
            <div class="note-box">
                <iframe src="https://note.com/embed/notes/nea7132e15dbe"
                    style="border: 0; display: block; max-width: 100%; width: 100%; padding: 0px; margin: 10px 0; position: static; visibility: visible;"
                    height="400"></iframe>
            </div>
            <a href="../profile.html" class="bubble">ゆい姉さんのプロフィール</a>
            <img src="../yui.png" alt="ゆい姉さん" class="yui-img">
        </aside>
    </div>

    <script>
        const words = ["自分を大切にね。", "明日はきっといい日になるわ。", "あなたの味方はここにいるわ。"];
        if (document.getElementById('daily-msg')) {{
            document.getElementById('daily-msg').innerText = words[Math.floor(Math.random() * words.length)];
        }}

        function drawOmikuji() {{
            const res = ["大吉：最高の出会いがあるかも！", "中吉：自分磨きが吉。", "吉：幸せが見つかる予感。"];
            if (document.getElementById('omikuji-result')) {{
                document.getElementById('omikuji-result').innerText = res[Math.floor(Math.random() * res.length)];
            }}
        }}
    </script>
    <script src="note-embed.js"></script>
</body>

</html>
"""

    with open(p, "w", encoding="utf-8") as f:
        f.write(page_html)

    json_records.append({
        "title": title,
        "description": desc,
        "date": date_dot,
        "url": f"posts/{filename}"
    })

print(f"All {len(articles_meta)} posts rewritten successfully.")

# Save updated questions.json and questions.js
with open(JSON_FILE, "w", encoding="utf-8") as f:
    json.dump(json_records, f, ensure_ascii=False, indent=2)

with open(JS_FILE, "w", encoding="utf-8") as f:
    f.write("const questions = " + json.dumps(json_records, ensure_ascii=False, indent=2) + ";\n")

print("Saved data/questions.json and data/questions.js.")

# Regenerate sitemaps
import generate_sitemap
generate_sitemap.generate_sitemap()
print("Sitemaps successfully refreshed.")
