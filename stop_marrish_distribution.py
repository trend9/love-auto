#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
stop_marrish_distribution.py
1. 相談記事29本に挿入されていたマリッシュの「おすすめの相談窓口」ボックスを「ココナラ占い＆お悩み相談（デフォルト）」に差し替え
2. generate_batch.py からマリッシュの出し分け条件を除去（デフォルトへ統合）
"""

import glob
import re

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

box_pattern = re.compile(
    r'<!-- おすすめの相談窓口（A8自然導線） -->\s*<div class=\"affiliate-recommend-box\".*?3HMQOI.*?</div>\s*</div>',
    re.DOTALL
)

posts = glob.glob('posts/*.html')
replaced_posts = []

for p in posts:
    if p == 'posts/remarriage-dating-marrish.html':
        continue
    with open(p, 'r', encoding='utf-8') as f:
        content = f.read()

    if '3HMQOI' in content:
        if box_pattern.search(content):
            new_content = box_pattern.sub(HTML_COCONALA_COUNSEL, content)
            with open(p, 'w', encoding='utf-8') as f:
                f.write(new_content)
            replaced_posts.append(p)
        else:
            print(f'Warning: 3HMQOI found but box pattern did not match in {p}')

print(f'Replaced marrish box in {len(replaced_posts)} posts:')
for p in replaced_posts:
    print(' ', p)

# 2. generate_batch.py の更新
with open('generate_batch.py', 'r', encoding='utf-8') as f:
    gb_code = f.read()

# is_matching のブロックを除去し、マッチングアプリ系もデフォルト（ココナラ相談）または適切な案件に倒す
# generate_batch.py 内の get_affiliate_box を修正
old_matching_block = '''    elif is_matching:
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
            </div>"""'''

if old_matching_block in gb_code:
    gb_code = gb_code.replace(old_matching_block, '')
    # is_matching の判定行も除去または整理
    gb_code = gb_code.replace("    is_matching = any(k in title for k in ['マッチングアプリ', '出会い', 'ペアーズ', 'タップル', 'with', '婚活アプリ']) or any(k in slug for k in ['dating-app', 'matching', 'app-'])\n", "")
    with open('generate_batch.py', 'w', encoding='utf-8') as f:
        f.write(gb_code)
    print('Updated generate_batch.py (removed marrish branch) successfully.')
else:
    print('Warning: old_matching_block not found in generate_batch.py')
