#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
update_remarriage_to_pappy.py
posts/remarriage-dating-marrish.html を指示書 pappy-replacement-instruction.md に従って
マリッシュからPappyへ差し替えるスクリプト
"""

with open('posts/remarriage-dating-marrish.html', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. メタ・構造化データ
old_title = '再婚・バツイチの婚活は怖くない｜理解あるパートナーと出会う心構えとマリッシュ活用法｜ゆい姉さんの恋愛相談室'
new_title = '再婚・バツイチの婚活は怖くない｜理解あるパートナーと出会う心構えとPappy活用法｜ゆい姉さんの恋愛相談室'
c = c.replace(old_title, new_title)

old_desc = '離婚歴やシングルマザー・ファザーであることを理由に恋を諦めていませんか？過去を人生の深みとして受け入れてくれるパートナーと出会うための心構えと、マリッシュ（marrish）の活用法をゆい姉さんが徹底解説。'
new_desc = '離婚歴やシングルマザー・ファザーであることを理由に恋を諦めていませんか？過去を人生の深みとして受け入れてくれるパートナーと出会うための心構えと、マッチングサービス「Pappy（パピー）」の活用法をゆい姉さんが徹底解説。'
c = c.replace(old_desc, new_desc)

old_h1 = '再婚・バツイチの婚活は怖くない｜理解あるパートナーと出会うための心構えとマリッシュ活用法【プロが本音解説】'
new_h1 = '再婚・バツイチの婚活は怖くない｜理解あるパートナーと出会うための心構えとPappy活用法【プロが本音解説】'
c = c.replace(old_h1, new_h1)

# 更新日・dateModifiedを2026-11-30に更新
c = c.replace('"dateModified": "2026-11-28"', '"dateModified": "2026-11-30"')
c = c.replace('更新日：2026年11月28日', '更新日：2026年11月30日')

# 冒頭の18禁・PR表記
# 「本記事はプロモーションを含みます」の直後に「※本記事で紹介するPappyは18歳未満の方はご利用いただけません（18禁）。」を追加
old_lead_top = '<span style="font-size: 0.8rem; color: #888; display: block; margin-bottom: 8px;">本記事はプロモーションを含みます</span>'
new_lead_top = '<span style="font-size: 0.8rem; color: #888; display: block; margin-bottom: 8px;">本記事はプロモーションを含みます</span>\n                <span style="font-size: 0.8rem; color: #888; display: block; margin-bottom: 8px;">※本記事で紹介するPappyは18歳未満の方はご利用いただけません（18禁）。</span>'
c = c.replace(old_lead_top, new_lead_top, 1)

# 3. 導入文の最終段落
old_intro_p = '今回は、再婚や子連れ婚活に温かい理解を持つパートナーと確実に出会い、幸せな家庭を再構築するための心構えと、再婚活特化型アプリ**『マリッシュ（marrish）』**の賢い活用法を徹底的に解説します。'
new_intro_p = '今回は、再婚や子連れ婚活に温かい理解を持つパートナーと確実に出会い、幸せな家庭を再構築するための心構えと、マッチングサービス『Pappy（パピー）』の賢い活用法を徹底的に解説します。'
c = c.replace(old_intro_p, new_intro_p)

# 4. 「3つの共通点」の3つ目
old_point3 = '<li><strong>『再婚理解コミュニティ』で出会いを探す：</strong>初婚の20代ばかりが集まる市場を避け、最初から「再婚・シンママ・シンパパ歓迎」を公言している安心のプラットフォームを選ぶこと。</li>'
new_point3 = '<li><strong>『自分のペースで会える場』で出会いを探す：</strong>初婚の20代ばかりが集まる市場を避け、カレンダー機能で自分の都合の良い日に会え、シークレットモードで身バレを防ぎながら気になる相手だけと出会えるサービスを選ぶこと。</li>'
c = c.replace(old_point3, new_point3)

# 5. 比較表
old_table_section = '''            <!-- 比較表セクション -->
            <section class="answer-section">
                <h2 class="section-title">【徹底比較】マリッシュと一般マッチングアプリ・結婚相談所の違い</h2>
                <p class="post-text">再婚活において、どのプラットフォームで活動すべきかを分かりやすく比較しました。</p>
                <div style="overflow-x: auto; margin: 20px 0;">
                    <table style="width: 100%; border-collapse: collapse; min-width: 600px; background: #fff; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                        <thead>
                            <tr style="background: #fce4ec; color: #d63384; text-align: left;">
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">項目</th>
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">マリッシュ（marrish）</th>
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">一般的なマッチングアプリ</th>
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">結婚相談所</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr style="border-bottom: 1px solid #f0f0f0;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">主な年齢層・会員層</td>
                                <td style="padding: 12px 15px; color: #d63384; font-weight: bold;">30代・40代・50代が中心<br><span style="font-size:0.75rem; color:#666;">（再婚・シングル率が非常に高い）</span></td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">20代〜30代前半中心<br><span style="font-size:0.75rem; color:#666;">（初婚希望が8〜9割）</span></td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">30代〜40代中心<br><span style="font-size:0.75rem; color:#666;">（初婚・再婚混在）</span></td>
                            </tr>
                            <tr style="border-bottom: 1px solid #f0f0f0; background: #fafafa;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">再婚・子連れへの理解</td>
                                <td style="padding: 12px 15px; color: #d63384; font-weight: bold;">★★★★★<br>リボンマークで理解者を一目で判別</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">★★☆☆☆<br>条件フィルターで弾かれやすい</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">★★★★☆<br>条件を理解した上でお見合い</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #f0f0f0;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">利用料金（女性）</td>
                                <td style="padding: 12px 15px; color: #d63384; font-weight: bold;">完全無料</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">基本無料</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">年間20万〜40万円程度</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #f0f0f0; background: #fafafa;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">おすすめな人</td>
                                <td style="padding: 12px 15px; font-weight: bold; color: #d63384;">引け目を感じずに自然体で理解あるパートナーを探したい人</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">20代の初婚者向け</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">短期間で手厚く成婚したい人</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </section>'''

new_table_section = '''            <!-- 比較表セクション -->
            <section class="answer-section">
                <h2 class="section-title">【徹底比較】Pappyと一般マッチングアプリ・結婚相談所の違い</h2>
                <p class="post-text">再婚活において、どのプラットフォームで活動すべきかを分かりやすく比較しました。</p>
                <div style="overflow-x: auto; margin: 20px 0;">
                    <table style="width: 100%; border-collapse: collapse; min-width: 600px; background: #fff; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                        <thead>
                            <tr style="background: #fce4ec; color: #d63384; text-align: left;">
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">項目</th>
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">Pappy（パピー）</th>
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">一般的なマッチングアプリ</th>
                                <th style="padding: 12px 15px; border-bottom: 2px solid #f8bbd0;">結婚相談所</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr style="border-bottom: 1px solid #f0f0f0;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">主な年齢層・会員層</td>
                                <td style="padding: 12px 15px; color: #d63384; font-weight: bold;">幅広い年代の会員が集まる出会い・コミュニティサービス<br><span style="font-size:0.75rem; color:#666;">（再婚特化ではありません）</span></td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">20代〜30代前半中心<br><span style="font-size:0.75rem; color:#666;">（初婚希望が8〜9割）</span></td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">30代〜40代中心<br><span style="font-size:0.75rem; color:#666;">（初婚・再婚混在）</span></td>
                            </tr>
                            <tr style="border-bottom: 1px solid #f0f0f0; background: #fafafa;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">再婚・子連れへの理解</td>
                                <td style="padding: 12px 15px; color: #d63384; font-weight: bold;">★★★☆☆<br>再婚特化の仕組みはないが、プロフィールで境遇を伝え、シークレットモードで気になる相手だけと出会える</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">★★☆☆☆<br>条件フィルターで弾かれやすい</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">★★★★☆<br>条件を理解した上でお見合い</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #f0f0f0;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">利用料金</td>
                                <td style="padding: 12px 15px; color: #d63384; font-weight: bold;">月額3,400円〜の有料プラン<br><span style="font-size:0.75rem; color:#666;">（詳細は公式ページで確認）</span></td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">基本無料</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">年間20万〜40万円程度</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #f0f0f0; background: #fafafa;">
                                <td style="padding: 12px 15px; font-weight: bold; color: #333;">おすすめな人</td>
                                <td style="padding: 12px 15px; font-weight: bold; color: #d63384;">自分のペースで会う日を決め、身バレせずに気になる相手と出会いたい人</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">20代の初婚者向け</td>
                                <td style="padding: 12px 15px; font-size: 0.9rem;">短期間で手厚く成婚したい人</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </section>'''
c = c.replace(old_table_section, new_table_section)

# 6. 向いている人・向いていない人
old_fit_section = '''            <!-- 向いている人・向いていない人 -->
            <section class="answer-section">
                <h2 class="section-title">マリッシュが『向いている人』と『向いていない人』</h2>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 15px; margin: 20px 0;">
                    <div style="background: #fdf2f4; border: 1px solid #f8d7da; border-radius: 8px; padding: 18px;">
                        <h3 style="color: #d63384; font-size: 1rem; margin-top: 0; margin-bottom: 10px;">⭕️ 向いている人</h3>
                        <ul style="padding-left: 20px; font-size: 0.9rem; color: #444; line-height: 1.7; margin: 0;">
                            <li>再婚希望、バツイチ、シングルマザー・ファザーの方</li>
                            <li>子育てや仕事の大変さを分かり合える同世代（30代〜50代）と出会いたい人</li>
                            <li>「リボンマーク」で最初から再婚理解者だけにアプローチしたい人</li>
                            <li>真剣度の高い落ち着いた恋活・婚活を進めたい大人の女性</li>
                        </ul>
                    </div>
                    <div style="background: #f4f6f8; border: 1px solid #e1e4e8; border-radius: 8px; padding: 18px;">
                        <h3 style="color: #555; font-size: 1rem; margin-top: 0; margin-bottom: 10px;">❌ 向いていない人</h3>
                        <ul style="padding-left: 20px; font-size: 0.9rem; color: #444; line-height: 1.7; margin: 0;">
                            <li>20代前半の若い異性とだけ出会いたい人</li>
                            <li>結婚願望がなく、気軽な遊び友達や飲み友達だけを探している人</li>
                            <li>相手に離婚歴や子どもがいることを絶対に許容できない人</li>
                        </ul>
                    </div>
                </div>
            </section>'''

new_fit_section = '''            <!-- 向いている人・向いていない人 -->
            <section class="answer-section">
                <h2 class="section-title">Pappyが『向いている人』と『向いていない人』</h2>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 15px; margin: 20px 0;">
                    <div style="background: #fdf2f4; border: 1px solid #f8d7da; border-radius: 8px; padding: 18px;">
                        <h3 style="color: #d63384; font-size: 1rem; margin-top: 0; margin-bottom: 10px;">⭕️ 向いている人</h3>
                        <ul style="padding-left: 20px; font-size: 0.9rem; color: #444; line-height: 1.7; margin: 0;">
                            <li>再婚希望、バツイチ、シングルマザー・ファザーの方で、新しい出会いの場を広げたい人</li>
                            <li>自分の都合の良い日に会って、まずは相性を確かめたい人</li>
                            <li>身バレを気にせず、気になる相手だけと出会いたい人</li>
                            <li>真剣度の高い落ち着いた恋活・婚活を進めたい大人の女性</li>
                        </ul>
                    </div>
                    <div style="background: #f4f6f8; border: 1px solid #e1e4e8; border-radius: 8px; padding: 18px;">
                        <h3 style="color: #555; font-size: 1rem; margin-top: 0; margin-bottom: 10px;">❌ 向いていない人</h3>
                        <ul style="padding-left: 20px; font-size: 0.9rem; color: #444; line-height: 1.7; margin: 0;">
                            <li>20代前半の若い異性とだけ出会いたい人</li>
                            <li>結婚願望がなく、気軽な遊び友達や飲み友達だけを探している人</li>
                            <li>結婚相談所のような仲人の手厚いサポートを求める人</li>
                            <li>会わずにメッセージだけで長くやり取りを続けたい人</li>
                        </ul>
                    </div>
                </div>
            </section>'''
c = c.replace(old_fit_section, new_fit_section)

# 7. 注意点
old_caution_section = '''            <!-- 注意点とデメリット -->
            <section class="answer-section">
                <h2 class="section-title">利用前に知っておくべき注意点とデメリット</h2>
                <div style="background: #fff; border: 1px solid #eee; border-radius: 8px; padding: 18px; margin: 15px 0;">
                    <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0;">1. 20代の若い会員数は大手アプリより少なめ</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6;">30代〜50代がメインボリュームのため、20代の会員を狙う場合には選択肢が少なくなります。ただし大人の落ち着いた再婚活にはこれ以上ない最適な母集団です。</p>
                    <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 15px;">2. 子供との対面タイミングは慎重に見極めること</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6;">相手がどれだけ理解のある人であっても、付き合ってすぐに子供に会わせるのは禁物です。まずは二人きりで信頼関係を深め、将来を見据えた段階で少しずつ時間をかけて会わせる配慮を忘れないようにしましょう。</p>
                </div>
            </section>'''

new_caution_section = '''            <!-- 注意点とデメリット -->
            <section class="answer-section">
                <h2 class="section-title">利用前に知っておくべき注意点とデメリット</h2>
                <div style="background: #fff; border: 1px solid #eee; border-radius: 8px; padding: 18px; margin: 15px 0;">
                    <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0;">1. Pappyは再婚特化のサービスではありません</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6;">再婚・子連れへの理解はプロフィールやメッセージで自分から伝える必要があります。境遇を最初から正直に書き、理解を示してくれる相手かどうかを見極めながら進めましょう。</p>
                    <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 15px;">2. 子供との対面タイミングは慎重に見極めること</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6;">相手がどれだけ理解のある人であっても、付き合ってすぐに子供に会わせるのは禁物です。まずは二人きりで信頼関係を深め、将来を見据えた段階で少しずつ時間をかけて会わせる配慮を忘れないようにしましょう。</p>
                </div>
            </section>'''
c = c.replace(old_caution_section, new_caution_section)

# 8. CTAブロック
old_cta_section = '''            <!-- アフィリエイト枠（マリッシュ単体） -->
            <section class="answer-section" style="background: #fff5f7; border: 2px solid #ffccd8; border-radius: 12px; padding: 25px 20px; margin: 30px 0;">
                <span style="font-size: 0.75rem; color: #888; background: #fff; padding: 2px 8px; border-radius: 4px; border: 1px solid #ddd;">PR</span>
                <h2 class="section-title" style="color: #d63384; border-bottom: 2px solid #d63384;">再婚・バツイチ婚活に特化した安心の出会い</h2>
                <p class="post-text">マリッシュ（marrish）は、再婚希望者やシンママ・シンパパを全力で応援する真剣マッチングアプリです。24時間365日の監視体制、年齢確認・本人確認の徹底など安全対策も万全。女性は完全無料で利用できますので、まずはどんな温かい会員がいるか覗いてみてください。</p>
                
                <div style="margin-top: 15px; padding: 18px; background: #fff; border-radius: 6px; box-shadow: 0 1px 4px rgba(0,0,0,0.05); text-align: center;">
                    <h3 style="font-size: 1.1rem; color: #d63384; margin-top: 0;">マリッシュ（marrish）｜温かい理解あるパートナー探し</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6; text-align: left; margin-bottom: 15px;">再婚理解の証である「リボンマーク」機能により、境遇を気にせず自然体でマッチングできます。同じ経験を持つパートナーだからこそ、深い共感と安心感に満ちた関係が築けます。</p>
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+3HMQOI+3N2M+67C4I" rel="nofollow sponsored" style="display: inline-block; background: #d63384; color: #fff; text-decoration: none; padding: 12px 30px; border-radius: 6px; font-weight: bold; font-size: 1rem;">マリッシュ（marrish）で理解ある温かいパートナーを探す</a>
                    <p style="font-size: 0.8rem; color: #888; margin-top: 8px;">※女性は完全無料。安心のニックネーム登録・実名非公開設計です。</p>
                </div>
            </section>'''

new_cta_section = '''            <!-- アフィリエイト枠（Pappy単体） -->
            <section class="answer-section" style="background: #fff5f7; border: 2px solid #ffccd8; border-radius: 12px; padding: 25px 20px; margin: 30px 0;">
                <span style="font-size: 0.75rem; color: #888; background: #fff; padding: 2px 8px; border-radius: 4px; border: 1px solid #ddd;">PR（18禁）</span>
                <h2 class="section-title" style="color: #d63384; border-bottom: 2px solid #d63384;">再婚活にも使える、自分のペースで会える出会い</h2>
                <p class="post-text">Pappy（パピー）は、カレンダー機能で自分の都合の良い日にすぐ会えるマッチングサービスです。シークレットモードで身バレせず、気になる特定の相手だけと出会えます。徹底した年齢確認と強固なセキュリティ体制で、安心して活動できます。まずはどんな会員がいるか覗いてみてください。</p>
                
                <div style="margin-top: 15px; padding: 18px; background: #fff; border-radius: 6px; box-shadow: 0 1px 4px rgba(0,0,0,0.05); text-align: center;">
                    <h3 style="font-size: 1.1rem; color: #d63384; margin-top: 0;">Pappy（パピー）｜カレンダーですぐ会えるマッチングサービス</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6; text-align: left; margin-bottom: 15px;">カレンダー機能ですぐに会える日がわかり、シークレットモードで身バレを防ぎながら気になる相手だけと出会えます。まずは自分のペースで、新しい出会いを始めてみてください。</p>
                    <p style="font-size: 0.8rem; color: #888; margin-bottom: 8px;">※本記事で紹介するPappyは18歳未満の方はご利用いただけません（18禁・PR）。</p>
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGXIL+F1SQJ6+22QA+NTJWY" rel="nofollow" style="display: inline-block; background: #d63384; color: #fff; text-decoration: none; padding: 12px 30px; border-radius: 6px; font-weight: bold; font-size: 1rem;">Pappyで気になる相手と出会う（18禁・PR）</a>
                    <p style="font-size: 0.8rem; color: #888; margin-top: 8px;">※18歳未満の方はご利用いただけません。月額3,400円〜の有料プランがあります。料金の詳細は公式ページでご確認ください。※このリンクは広告（PR）です。</p>
                </div>
            </section>'''
c = c.replace(old_cta_section, new_cta_section)

# 9. FAQ（HTML本体）
old_faq_section = '''            <!-- よくある質問（FAQ） -->
            <section class="answer-section">
                <h2 class="section-title">再婚活・マリッシュに関するよくある質問（FAQ）</h2>
                <div style="margin-top: 15px;">
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q1. バツイチや子持ちであることはいつ相手に伝えるべきですか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">マッチングアプリではプロフィールにあらかじめ記載しておくのが鉄則です。マリッシュなら『リボンマーク（再婚理解の印）』があるため、最初から理解のある相手だけに絞って出会えます。</p>
                    </div>
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q2. シングルマザーですが、子供を優先しながら活動できますか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">はい。マリッシュには同じくシングルファザーの方や、子育てに深い理解を示す大人の男性が多数登録しているため、子供の急な体調不良や行事にも温かい配慮を受けやすい環境です。</p>
                    </div>
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q3. 女性の利用料金はいくらですか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">マリッシュは女性完全無料で利用できます。男性も月額制（3,000円台〜）で利用できるため、真剣度の高い会員が集まりやすいのが特徴です。</p>
                    </div>
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q4. 再婚活で初婚の方とマッチングすることは可能ですか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">十分可能です。『自立した大人の女性とお互いを支え合いたい』という思いから、あえて再婚女性を希望する誠実な初婚男性も多数活動しています。</p>
                    </div>
                </div>
            </section>'''

new_faq_section = '''            <!-- よくある質問（FAQ） -->
            <section class="answer-section">
                <h2 class="section-title">再婚活・Pappyに関するよくある質問（FAQ）</h2>
                <div style="margin-top: 15px;">
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q1. バツイチや子持ちであることはいつ相手に伝えるべきですか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">マッチングアプリではプロフィールにあらかじめ記載しておくのが鉄則です。Pappyにはシークレットモードがあるため、身バレを気にせず、気になる相手だけに絞って出会うことができます。境遇を正直に書いた上で、理解を示してくれる相手を見極めましょう。</p>
                    </div>
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q2. シングルマザーですが、子供を優先しながら活動できますか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">はい。Pappyはカレンダー機能で自分の都合の良い日に会えるため、子どもの行事や体調に合わせて無理なく活動できます。子育てを優先する姿勢をプロフィールで伝え、理解のある相手を選びましょう。</p>
                    </div>
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q3. Pappyの利用料金はいくらですか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">Pappyは月額3,400円〜の有料プランがあります。料金プランの詳細は公式ページでご確認ください。</p>
                    </div>
                    <div style="margin-bottom: 18px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eee;">
                        <h3 style="font-size: 0.95rem; color: #d63384; margin-top: 0; margin-bottom: 8px;">Q4. 再婚活で初婚の方とマッチングすることは可能ですか？</h3>
                        <p style="font-size: 0.9rem; color: #444; margin: 0; line-height: 1.6;">十分可能です。「自立した大人の女性とお互いを支え合いたい」という思いから、再婚女性との出会いを希望する誠実な初婚男性もいます。プロフィールで自分の考えを正直に伝えることが大切です。</p>
                    </div>
                </div>
            </section>'''
c = c.replace(old_faq_section, new_faq_section)

# 10. JSON-LD FAQ部分の更新
old_jsonld_faq = '''      "mainEntity": [
        {
          "@type": "Question",
          "name": "バツイチや子持ちであることはいつ相手に伝えるべきですか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "マッチングアプリではプロフィールにあらかじめ記載しておくのが鉄則です。マリッシュなら『リボンマーク（再婚理解の印）』があるため、最初から理解のある相手だけに絞って出会えます。"
          }
        },
        {
          "@type": "Question",
          "name": "シングルマザーですが、子供を優先しながら活動できますか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "はい。マリッシュには同じくシングルファザーの方や、子育てに深い理解を示す大人の男性が多数登録しているため、子供の急な体調不良や行事にも温かい配慮を受けやすい環境です。"
          }
        },
        {
          "@type": "Question",
          "name": "女性の利用料金はいくらですか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "マリッシュは女性完全無料で利用できます。男性も月額制（3,000円台〜）で利用できるため、真剣度の高い会員が集まりやすいのが特徴です。"
          }
        },
        {
          "@type": "Question",
          "name": "再婚活で初婚の方とマッチングすることは可能ですか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "十分可能です。『自立した大人の女性とお互いを支え合いたい』という思いから、あえて再婚女性を希望する誠実な初婚男性も多数活動しています。"
          }
        }
      ]'''

new_jsonld_faq = '''      "mainEntity": [
        {
          "@type": "Question",
          "name": "バツイチや子持ちであることはいつ相手に伝えるべきですか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "マッチングアプリではプロフィールにあらかじめ記載しておくのが鉄則です。Pappyにはシークレットモードがあるため、身バレを気にせず、気になる相手だけに絞って出会うことができます。境遇を正直に書いた上で、理解を示してくれる相手を見極めましょう。"
          }
        },
        {
          "@type": "Question",
          "name": "シングルマザーですが、子供を優先しながら活動できますか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "はい。Pappyはカレンダー機能で自分の都合の良い日に会えるため、子どもの行事や体調に合わせて無理なく活動できます。子育てを優先する姿勢をプロフィールで伝え、理解のある相手を選びましょう。"
          }
        },
        {
          "@type": "Question",
          "name": "Pappyの利用料金はいくらですか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Pappyは月額3,400円〜の有料プランがあります。料金プランの詳細は公式ページでご確認ください。"
          }
        },
        {
          "@type": "Question",
          "name": "再婚活で初婚の方とマッチングすることは可能ですか？",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "十分可能です。「自立した大人の女性とお互いを支え合いたい」という思いから、再婚女性との出会いを希望する誠実な初婚男性もいます。プロフィールで自分の考えを正直に伝えることが大切です。"
          }
        }
      ]'''
c = c.replace(old_jsonld_faq, new_jsonld_faq)

with open('posts/remarriage-dating-marrish.html', 'w', encoding='utf-8') as f:
    f.write(c)

print('Updated posts/remarriage-dating-marrish.html successfully.')
