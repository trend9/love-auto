#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
apply_monetize_1129b.py
指示書 antigravity-monetize-1129b.md に基づく変更反映スクリプト
1. C項（Amazon）のクナイプ バスソルト（B001C84TWO）を全ページから削除
2. Yahooアフィリエイトリンク4点（セルフケア文脈）を文脈に合うハブ・代表記事に設置
"""

import os
import glob
import re

# --- Yahoo 商品ボックス定義 ---

# 1. めぐりズム 蒸気めぐるアイマスク ミモザの香り 12枚入
# 文脈：「眠れない夜」「彼のことを考えて寝つけない」系の記事・ハブに、夜のセルフケアとして。
HTML_YAHOO_MEGURISM = '''<!-- おすすめのセルフケアアイテム（Yahoo自然導線） -->
            <div class="yahoo-recommend-box" style="background: #fafbfc; border: 1px solid #e1e8ed; border-radius: 14px; padding: 18px 20px; margin: 25px 0;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                    <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 夜のセルフケア習慣</span>
                    <span style="font-size: 0.72rem; color: #718096;">目元あったかリラックス</span>
                </div>
                <p style="font-size: 0.88rem; color: #333; line-height: 1.6; margin: 0 0 10px;">
                    彼のことを考えて寝つけない夜や、スマホの通知を気にして疲れた目元に。心地よい蒸気と華やかなミモザの香りが、張りつめた気分をじんわりほぐして穏やかな眠りへと誘ってくれます。
                </p>
                <div style="text-align: right;">
                    <a href="https://yahoo.jp/8BTFkQ" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                        めぐりズム 蒸気めぐるアイマスク ミモザの香り 12枚入（Yahoo!ショッピング）を見る →
                    </a>
                </div>
            </div>'''

# 2. クナイプ バスソルト オレンジ・リンデンバウムの香り 850g
# 文脈：失恋・別れ・不安系の記事に「心身をほぐすバスタイム」として。
HTML_YAHOO_KNEIPP = '''<!-- おすすめのセルフケアアイテム（Yahoo自然導線） -->
            <div class="yahoo-recommend-box" style="background: #fafbfc; border: 1px solid #e1e8ed; border-radius: 14px; padding: 18px 20px; margin: 25px 0;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                    <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 心身をほぐすバスタイム</span>
                    <span style="font-size: 0.72rem; color: #718096;">発汗・温まりセルフケア</span>
                </div>
                <p style="font-size: 0.88rem; color: #333; line-height: 1.6; margin: 0 0 10px;">
                    失恋や別れの不安で胸が締めつけられる夜は、温かいお湯にゆっくり浸かって身体の緊張をほどいてあげて。オレンジと菩提樹（リンデンバウム）の優しい香りが、傷ついた心を温かく包み込んでくれます。
                </p>
                <div style="text-align: right;">
                    <a href="https://yahoo.jp/SDseio" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                        クナイプ バスソルト オレンジ・リンデンバウムの香り 850g（Yahoo!ショッピング）を見る →
                    </a>
                </div>
            </div>'''

# 3. あずきのチカラ 首肩用
# 文脈：仕事疲れ・同棲生活の疲れ系の記事に「一日の疲れを温めてほぐす」として。
HTML_YAHOO_AZUKI = '''<!-- おすすめのセルフケアアイテム（Yahoo自然導線） -->
            <div class="yahoo-recommend-box" style="background: #fafbfc; border: 1px solid #e1e8ed; border-radius: 14px; padding: 18px 20px; margin: 25px 0;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                    <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 一日の疲れを温めてほぐす</span>
                    <span style="font-size: 0.72rem; color: #718096;">天然あずきの蒸気温熱</span>
                </div>
                <p style="font-size: 0.88rem; color: #333; line-height: 1.6; margin: 0 0 10px;">
                    仕事の忙しさや日々の家事・生活のすれ違いで肩に力が入っていませんか？電子レンジで温めるだけの天然あずきの重みと蒸気が、首から肩までじっくり温めて深いコリと疲れをほぐしてくれます。
                </p>
                <div style="text-align: right;">
                    <a href="https://yahoo.jp/7ysMRb" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                        あずきのチカラ 首肩用（Yahoo!ショッピング）を見る →
                    </a>
                </div>
            </div>'''

# 4. ロクシタン ハンドクリーム サクラ＆ローズ 30ml×2 ギフトセット
# 文脈：自分磨き・自分へのご褒美文脈の記事に。
HTML_YAHOO_LOCCITANE = '''<!-- おすすめのセルフケアアイテム（Yahoo自然導線） -->
            <div class="yahoo-recommend-box" style="background: #fafbfc; border: 1px solid #e1e8ed; border-radius: 14px; padding: 18px 20px; margin: 25px 0;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                    <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 自分へのご褒美ハンドケア</span>
                    <span style="font-size: 0.72rem; color: #718096;">華やかな香りで気分アップ</span>
                </div>
                <p style="font-size: 0.88rem; color: #333; line-height: 1.6; margin: 0 0 10px;">
                    恋に前向きになるための第一歩は、自分自身を大切に労わること。手肌をしっとり潤すロクシタンのサクラとローズの香りは、ふとした仕草で心を満たしてくれる最高のご褒美ケアです。
                </p>
                <div style="text-align: right;">
                    <a href="https://yahoo.jp/xDc99e" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                        ロクシタン ハンドクリーム サクラ＆ローズ 30ml×2 ギフトセット（Yahoo!ショッピング）を見る →
                    </a>
                </div>
            </div>'''


def step1_remove_amazon_kneipp():
    """全ファイルから Amazon クナイプ バスソルト（B001C84TWO）の導線を完全削除"""
    all_html = glob.glob('*.html') + glob.glob('posts/*.html')
    removed_files = []

    # 相談記事用の正規表現
    amz_box_pattern = re.compile(
        r'\s*<!-- おすすめのセルフケアアイテム（Amazon自然導線） -->\s*<div class=\"amazon-recommend-box\".*?B001C84TWO.*?</div>\s*</div>',
        re.DOTALL
    )

    for f in all_html:
        with open(f, 'r', encoding='utf-8') as fp:
            content = fp.read()

        if 'B001C84TWO' not in content:
            continue

        orig_len = len(content)

        # 1. 相談記事での置換
        if amz_box_pattern.search(content):
            content = amz_box_pattern.sub('', content)

        # 2. ハブページ（reconciliation.html, unrequited-love.html）等での個別タグ置換
        if 'B001C84TWO' in content:
            # ハブページ内のセルフケア用divブロックを削除
            hub_div_pattern = re.compile(
                r'\s*<!-- 眠れない夜のセルフケア（Amazon自然導線） -->\s*<div style=\"background: #fff; border: 1px solid #e1e8ed;.*?B001C84TWO.*?</div>\s*</div>',
                re.DOTALL
            )
            content = hub_div_pattern.sub('', content)

        if len(content) != orig_len:
            with open(f, 'w', encoding='utf-8') as fp:
                fp.write(content)
            removed_files.append(f)

    print(f"[Step 1] Removed Amazon Kneipp from {len(removed_files)} files: {removed_files}")


def step2_install_yahoo_links():
    """Yahooアフィリエイトリンク4点を各2〜4ページに設置"""

    # 1. めぐりズム（夜のセルフケア：unrequited-loveハブ + 深夜の不安・寝つけない系代表記事3本）
    megurism_targets = [
        'unrequited-love.html',
        'posts/unrequited-love-advice-late-at-20260517.html',
        'posts/cheating-psychology-late-at-ni-20260324.html',
        'posts/dating-app-anxiety-late-at-nig-20260509.html'
    ]

    # 2. クナイプ バスソルト（心身をほぐすバスタイム：reconciliationハブ + 失恋・別れ・不安系代表記事3本）
    kneipp_targets = [
        'reconciliation.html',
        'posts/breakup-advice-after-breakup-20260305.html',
        'posts/breakup-anxiety-after-1-year-20260309.html',
        'posts/breakup-strategy-late-at-night-20260408.html'
    ]

    # 3. あずきのチカラ（仕事疲れ・同棲生活の疲れ：cohabitationハブ + 疲れ・仕事系代表記事2本）
    azuki_targets = [
        'cohabitation.html',
        'posts/how-to-deal-with-a-workaholic--20260215.html',
        'posts/love-advice-1-20260526.html'
    ]

    # 4. ロクシタン ハンドクリーム（自分磨き・ご褒美：自分磨き代表記事3本）
    loccitane_targets = [
        'posts/self-love-after-a-toxic-relati-20260226.html',
        'posts/self-improvement-advice-during-20260510.html',
        'posts/self-improvement-success-tip-d-20260313.html'
    ]

    # 設置実行
    installed = {
        'megurism': [],
        'kneipp': [],
        'azuki': [],
        'loccitane': []
    }

    # 1. めぐりズム
    for path in megurism_targets:
        with open(path, 'r', encoding='utf-8') as fp:
            content = fp.read()
        if 'yahoo.jp/8BTFkQ' in content:
            continue
        if path == 'unrequited-love.html':
            # ハブ内のHariquaセクションの末尾、または内部リンクの前に追加
            target = '            <!-- 他の専門相談室への内部リンク -->'
            box_in_hub = f'''
                <!-- 眠れない夜のセルフケア（Yahoo自然導線） -->
                <div style="background: #fff; border: 1px solid #e1e8ed; border-radius: 12px; padding: 16px; margin-top: 15px;">
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 6px;">
                        <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 夜のセルフケア習慣</span>
                        <span style="font-size: 0.72rem; color: #718096;">目元あったかリラックス</span>
                    </div>
                    <p style="font-size: 0.85rem; color: #444; line-height: 1.6; margin: 0 0 10px;">
                        彼のことを考えて寝つけない夜や、スマホの通知を気にして疲れた目元に。心地よい蒸気と華やかなミモザの香りが、張りつめた気分をじんわりほぐして穏やかな眠りへと誘ってくれます。
                    </p>
                    <div style="text-align: right;">
                        <a href="https://yahoo.jp/8BTFkQ" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                            めぐりズム 蒸気めぐるアイマスク ミモザの香り 12枚入（Yahoo!ショッピング）を見る →
                        </a>
                    </div>
                </div>'''
            if '</section>' in content:
                # Hariquaセクション（</section>）の直前に入れ込む
                idx_hariqua = content.find('スピリチュアルジュエリー「Hariqua（ハリックァ）」')
                idx_close = content.find('</section>', idx_hariqua)
                content = content[:idx_close] + box_in_hub + '\n            ' + content[idx_close:]
        else:
            # 相談記事（affiliate-recommend-boxの直後）
            idx_box = content.find('affiliate-recommend-box')
            idx_end = content.find('</div>\n            </div>', idx_box) + len('</div>\n            </div>')
            content = content[:idx_end] + f'\n\n            {HTML_YAHOO_MEGURISM}' + content[idx_end:]

        with open(path, 'w', encoding='utf-8') as fp:
            fp.write(content)
        installed['megurism'].append(path)

    # 2. クナイプ（Yahoo）
    for path in kneipp_targets:
        with open(path, 'r', encoding='utf-8') as fp:
            content = fp.read()
        if 'yahoo.jp/SDseio' in content:
            continue
        if path == 'reconciliation.html':
            box_in_hub = f'''
                <!-- 心身をほぐすバスタイム（Yahoo自然導線） -->
                <div style="background: #fff; border: 1px solid #e1e8ed; border-radius: 12px; padding: 16px; margin-top: 15px;">
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 6px;">
                        <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 心身をほぐすバスタイム</span>
                        <span style="font-size: 0.72rem; color: #718096;">発汗・温まりセルフケア</span>
                    </div>
                    <p style="font-size: 0.85rem; color: #444; line-height: 1.6; margin: 0 0 10px;">
                        失恋や別れの不安で胸が締めつけられる夜は、温かいお湯にゆっくり浸かって身体の緊張をほどいてあげて。オレンジと菩提樹の優しい香りが、傷ついた心を温かく包み込んでくれます。
                    </p>
                    <div style="text-align: right;">
                        <a href="https://yahoo.jp/SDseio" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                            クナイプ バスソルト オレンジ・リンデンバウムの香り 850g（Yahoo!ショッピング）を見る →
                        </a>
                    </div>
                </div>'''
            idx_hariqua = content.find('スピリチュアルジュエリー「Hariqua（ハリックァ）」')
            idx_close = content.find('</section>', idx_hariqua)
            content = content[:idx_close] + box_in_hub + '\n            ' + content[idx_close:]
        else:
            idx_box = content.find('affiliate-recommend-box')
            idx_end = content.find('</div>\n            </div>', idx_box) + len('</div>\n            </div>')
            content = content[:idx_end] + f'\n\n            {HTML_YAHOO_KNEIPP}' + content[idx_end:]

        with open(path, 'w', encoding='utf-8') as fp:
            fp.write(content)
        installed['kneipp'].append(path)

    # 3. あずきのチカラ（Yahoo）
    for path in azuki_targets:
        with open(path, 'r', encoding='utf-8') as fp:
            content = fp.read()
        if 'yahoo.jp/7ysMRb' in content:
            continue
        if path == 'cohabitation.html':
            box_in_hub = f'''
                <!-- 一日の疲れを温めてほぐす（Yahoo自然導線） -->
                <div style="background: #fff; border: 1px solid #e1e8ed; border-radius: 12px; padding: 16px; margin-top: 15px;">
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 6px;">
                        <span style="background: #ff0033; color: #fff; font-size: 0.72rem; font-weight: bold; padding: 2px 8px; border-radius: 14px;">PR 一日の疲れを温めてほぐす</span>
                        <span style="font-size: 0.72rem; color: #718096;">天然あずきの蒸気温熱</span>
                    </div>
                    <p style="font-size: 0.85rem; color: #444; line-height: 1.6; margin: 0 0 10px;">
                        仕事の忙しさや日々の家事・生活のすれ違いで肩に力が入っていませんか？電子レンジで温めるだけの天然あずきの重みと蒸気が、首から肩までじっくり温めて深いコリと疲れをほぐしてくれます。
                    </p>
                    <div style="text-align: right;">
                        <a href="https://yahoo.jp/7ysMRb" rel="nofollow sponsored" target="_blank" style="color: #c2185b; font-weight: bold; font-size: 0.85rem; text-decoration: underline;">
                            あずきのチカラ 首肩用（Yahoo!ショッピング）を見る →
                        </a>
                    </div>
                </div>'''
            # Utukkyの直前または直後に入れ込む
            idx_utukky = content.find('Utukky')
            idx_close = content.find('</div>\n            </section>', idx_utukky)
            content = content[:idx_close + len('</div>')] + '\n' + box_in_hub + content[idx_close + len('</div>'):]
        else:
            idx_box = content.find('affiliate-recommend-box')
            idx_end = content.find('</div>\n            </div>', idx_box) + len('</div>\n            </div>')
            content = content[:idx_end] + f'\n\n            {HTML_YAHOO_AZUKI}' + content[idx_end:]

        with open(path, 'w', encoding='utf-8') as fp:
            fp.write(content)
        installed['azuki'].append(path)

    # 4. ロクシタン（Yahoo）
    for path in loccitane_targets:
        with open(path, 'r', encoding='utf-8') as fp:
            content = fp.read()
        if 'yahoo.jp/xDc99e' in content:
            continue
        idx_box = content.find('affiliate-recommend-box')
        idx_end = content.find('</div>\n            </div>', idx_box) + len('</div>\n            </div>')
        content = content[:idx_end] + f'\n\n            {HTML_YAHOO_LOCCITANE}' + content[idx_end:]

        with open(path, 'w', encoding='utf-8') as fp:
            fp.write(content)
        installed['loccitane'].append(path)

    print("[Step 2] Installed Yahoo links:")
    for k, v in installed.items():
        print(f"  {k}: {len(v)} pages -> {v}")


if __name__ == '__main__':
    step1_remove_amazon_kneipp()
    step2_install_yahoo_links()
