#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
apply_monetize_1129.py
指示書 antigravity-monetize-1129.md に基づく収益化リンク組み込みスクリプト
"""

import os
import glob
import re

# 1. テンプレート定義（PR表記必須、押し売り感なし、メタ情報なし）

# (1) ココナラ電話占い（彼の気持ちが知りたい系：復縁・別れ・未読無視など）
HTML_COCONALA_PHONE = '''<!-- おすすめの相談窓口（A8自然導線） -->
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
            </div>'''

# (2) ココナラ占い＆お悩み相談（浮気不安・悩み相談全般・デフォルト）
HTML_COCONALA_COUNSEL = '''<!-- おすすめの相談窓口（A8自然導線） -->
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
            </div>'''

# (3) 結婚相談所比較ネット（結婚・婚活・将来不安系）
HTML_KEKKON = '''<!-- おすすめの相談窓口（A8自然導線） -->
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
            </div>'''

# (4) マリッシュ（マッチングアプリ・出会い系）
HTML_MARRISH = '''<!-- おすすめの相談窓口（A8自然導線） -->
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
            </div>'''

# (5) THE KISS（記念日・カップルテーマ）
HTML_THE_KISS = '''<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR ふたりの絆を形にする</span>
                    <span style="font-size: 0.75rem; color: #888;">ペアジュエリー公式通販</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「大切な記念日に、二人の絆を深めたい」寄り添い合う記念のペアアイテム</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    一緒に暮らす日々や特別な記念日。言葉だけでは照れくさい想いも、いつでも身につけられるペアジュエリーがあれば自然と温かい気持ちが続きます。お互いを思いやる記念のギフトに。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> ペアアイテムは「ふたりの歩みを肯定する小さなお守り」。節目のお祝いや感謝を伝えるきっかけにしてみてくださいね。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+2BYEC2+1O28+I0SHE" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        「THE KISS」公式通販でふたりにぴったりのペアジュエリーを探してみる →
                    </a>
                </div>
            </div>'''

# (6) カラーによる心理診断（愛着スタイル・自分磨き系）
HTML_COLOR = '''<!-- おすすめの相談窓口（A8自然導線） -->
            <div class="affiliate-recommend-box" style="background: linear-gradient(135deg, #fff9fb 0%, #fff0f5 100%); border: 2px solid #ffccd8; border-radius: 16px; padding: 22px; margin: 30px 0; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                    <span style="background: #d63384; color: #fff; font-size: 0.75rem; font-weight: bold; padding: 3px 10px; border-radius: 20px;">PR 自分の恋愛傾向を知る</span>
                    <span style="font-size: 0.75rem; color: #888;">色彩心理・本格診断</span>
                </div>
                <h3 style="font-size: 1.05rem; color: #c2185b; margin: 0 0 10px;">「なぜ同じ恋愛パターンで悩んでしまうの？」無意識の自分に気づく心理診断</h3>
                <p style="font-size: 0.88rem; color: #444; line-height: 1.7; margin: 0 0 14px;">
                    相手に振り回されたり、不安で重くなってしまったりするのは、あなたの愛着パターンや深層心理がサインを出しているから。色彩心理を通じた客観的な診断で、自分本来の魅力と心地よい愛され方を見つけましょう。
                </p>
                <div style="background: #fff; border-radius: 10px; padding: 12px 16px; margin-bottom: 15px; border-left: 4px solid #d63384; font-size: 0.85rem; color: #555;">
                    💡 <strong>ゆい姉さんのおすすめ：</strong> 自分磨きの一番の近道は「自分の心のクセを知ること」。色から見えてくる心理傾向を整理して、ブレない自信を育ててみてくださいね。
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px;">
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+2ARJ4I+GE+61C2Q" rel="nofollow sponsored" style="display: block; text-align: center; background: #d63384; color: #ffffff; text-decoration: none; padding: 12px 20px; border-radius: 30px; font-weight: bold; font-size: 0.95rem; box-shadow: 0 4px 10px rgba(214, 51, 132, 0.25);">
                        「カラーによる心理診断」であなたの本当の恋愛傾向と深層心理を紐解いてみる →
                    </a>
                </div>
            </div>'''

# (7) Amazon クナイプ バスソルト（失恋・別れ・不安系・眠れない夜）
HTML_AMAZON_KNEIPP = '''<!-- おすすめのセルフケアアイテム（Amazon自然導線） -->
            <div class="amazon-recommend-box" style="background: #fafbfc; border: 1px solid #e1e8ed; border-radius: 14px; padding: 18px 20px; margin: 25px 0;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                    <span style="background: #4a5568; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 眠れない夜のセルフケア</span>
                    <span style="font-size: 0.72rem; color: #718096;">バスタイム習慣</span>
                </div>
                <p style="font-size: 0.88rem; color: #333; line-height: 1.6; margin: 0 0 10px;">
                    不安で胸が苦しい夜や頭が冴えて眠れない時は、温かいお湯に浸かって身体の緊張をほどくことが大切。オレンジとリンデンバウム（菩提樹）の優しい香りが、傷ついた心をじんわり包み込んでくれます。
                </p>
                <div style="text-align: right;">
                    <a href="https://www.amazon.co.jp/dp/B001C84TWO?tag=mattan0290c-22" rel="nofollow sponsored" target="_blank" style="color: #2b6cb0; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                        クナイプ バスソルト オレンジ・リンデンバウムの香り（Amazon公式）を見る →
                    </a>
                </div>
            </div>'''

# (8) Amazon Utukky シルク枕カバー（自分磨き・美容・睡眠・同棲美髪ケア）
HTML_AMAZON_UTUKKY = '''<!-- おすすめのセルフケアアイテム（Amazon自然導線） -->
            <div class="amazon-recommend-box" style="background: #fafbfc; border: 1px solid #e1e8ed; border-radius: 14px; padding: 18px 20px; margin: 25px 0;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                    <span style="background: #4a5568; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 寝ている間の美髪ケア</span>
                    <span style="font-size: 0.72rem; color: #718096;">自分磨きルーティン</span>
                </div>
                <p style="font-size: 0.88rem; color: #333; line-height: 1.6; margin: 0 0 10px;">
                    自分磨きは日々の小さな睡眠環境から。天然シルクの枕カバーなら、睡眠中の髪の摩擦や乾燥ダメージを防ぎ、朝起きた時のまとまりやツヤ感をキープ。ふたりで過ごす朝にも自信が持てます。
                </p>
                <div style="text-align: right;">
                    <a href="https://www.amazon.co.jp/dp/B09MS6F2KD?tag=mattan0290c-22" rel="nofollow sponsored" target="_blank" style="color: #2b6cb0; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                        Utukky シルク枕カバー 43×63cm（Amazon公式）を見る →
                    </a>
                </div>
            </div>'''

# 特定の置き先リスト
THEKISS_POSTS = {
    'posts/boyfriend-forgot-our-anniversa-20260215.html',
    'posts/living-together-how-to-split-c-20260216.html',
    'posts/should-we-have-a-joint-bank-ac-20260302.html',
    'posts/how-to-spice-up-a-long-term-re-20260216.html',
    'posts/financial-disagreements-in-rel-20260216.html'
}

COLOR_POSTS = {
    'posts/avoidant-attachment-style-dati-20260227.html',
    'posts/anxious-attachment-style-advic-20260226.html',
    'posts/self-love-after-a-toxic-relati-20260226.html',
    'posts/self-improvement-advice-during-20260510.html',
    'posts/self-improvement-panic-with-yo-20260307.html',
    'posts/self-improvement-success-tip-d-20260313.html'
}

KNEIPP_POSTS = {
    'posts/breakup-advice-after-breakup-20260305.html',
    'posts/breakup-anxiety-after-1-year-20260309.html',
    'posts/unrequited-love-advice-late-at-20260517.html'
}

UTUKKY_POSTS = {
    'posts/self-improvement-strategy-duri-20260325.html',
    'posts/self-improvement-trouble-after-20260422.html'
}

GUIDE_POSTS = {
    'posts/hero-marriage-review.html', 'posts/online-marriage-agency.html',
    'posts/bridal-tulip-review.html', 'posts/remarriage-dating-marrish.html',
    'posts/marriage-agency-guide.html', 'posts/phone-fortune-guide.html',
    'posts/excellence-aoyama-review.html', 'posts/matching-app-photo-guide.html'
}

BOX_REGEX = re.compile(r'<!-- おすすめの相談窓口（A8自然導線） -->\s*<div class=\"affiliate-recommend-box\".*?</div>\s*</div>', re.DOTALL)

def process_consultation_posts():
    posts = glob.glob('posts/*.html')
    consultation_posts = [p for p in posts if p not in GUIDE_POSTS]
    print(f"Total consultation posts to process: {len(consultation_posts)}")

    stats = {
        'the_kiss': [],
        'color': [],
        'kekkon': [],
        'marrish': [],
        'coconala_phone': [],
        'coconala_counsel': [],
        'kneipp': [],
        'utukky': []
    }

    for p in consultation_posts:
        with open(p, 'r', encoding='utf-8') as f:
            content = f.read()

        title_m = re.search(r'<title>(.*?)</title>', content)
        title = title_m.group(1) if title_m else p

        # 案件選定
        selected_box = None
        category = None

        if p in THEKISS_POSTS:
            selected_box = HTML_THE_KISS
            category = 'the_kiss'
        elif p in COLOR_POSTS:
            selected_box = HTML_COLOR
            category = 'color'
        else:
            is_marriage = any(k in title for k in ['結婚', '婚活', '入籍', 'プロポーズ', '婚約', 'お見合い']) or any(k in p for k in ['marriage', 'wedding'])
            is_matching = any(k in title for k in ['マッチングアプリ', '出会い', 'ペアーズ', 'タップル', 'with', '婚活アプリ']) or any(k in p for k in ['dating-app', 'matching', 'app-'])
            is_counsel = any(k in title for k in ['浮気', '不倫', '浮気疑惑', '信用できない', '疑ってしまう', '嫉妬', '束縛', '人間関係', 'モヤモヤ']) or any(k in p for k in ['affair', 'cheating', 'trust-issues', 'jealousy'])
            is_fortune = any(k in title for k in ['復縁', '別れ', '未読無視', '既読スルー', '音信不通', '連絡が来ない', '彼の気持ち', '彼の本音', '脈あり', '脈なし', '冷めた', 'LINEが来ない', '片思い', '素っ気ない']) or any(k in p for k in ['breakup', 'unrequited', 'silent-treatment', 'reconciliation', 'losing-interest'])

            if is_marriage:
                selected_box = HTML_KEKKON
                category = 'kekkon'
            elif is_matching:
                selected_box = HTML_MARRISH
                category = 'marrish'
            elif is_counsel:
                selected_box = HTML_COCONALA_COUNSEL
                category = 'coconala_counsel'
            elif is_fortune:
                selected_box = HTML_COCONALA_PHONE
                category = 'coconala_phone'
            else:
                selected_box = HTML_COCONALA_COUNSEL
                category = 'coconala_counsel'

        stats[category].append(p)

        # 既存ボックスの置換
        if BOX_REGEX.search(content):
            content = BOX_REGEX.sub(selected_box, content)
        else:
            # 万一ない場合はまとめセクションの前または末尾に追加
            if '<section class="answer-section">' in content:
                content = content.replace('<section class="answer-section">', f'{selected_box}\n\n            <section class="answer-section">', 1)
            else:
                content = content.replace('</article>', f'{selected_box}\n        </article>', 1)

        # Amazon商品の補助追加
        if p in KNEIPP_POSTS:
            if 'B001C84TWO' not in content:
                # 相談窓口ボックスの直後に追加
                content = content.replace(selected_box, f'{selected_box}\n\n            {HTML_AMAZON_KNEIPP}')
                stats['kneipp'].append(p)
        elif p in UTUKKY_POSTS:
            if 'B09MS6F2KD' not in content:
                content = content.replace(selected_box, f'{selected_box}\n\n            {HTML_AMAZON_UTUKKY}')
                stats['utukky'].append(p)

        with open(p, 'w', encoding='utf-8') as f:
            f.write(content)

    print("Consultation posts update complete. Stats:")
    for k, v in stats.items():
        print(f"  {k}: {len(v)} pages")
    return stats

if __name__ == '__main__':
    process_consultation_posts()
