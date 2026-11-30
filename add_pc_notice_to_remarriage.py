#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
add_pc_notice_to_remarriage.py
posts/remarriage-dating-marrish.html にPC読者向けのスマホ専用注記＆結婚相談所比較ネット案内を追加する
"""

with open('posts/remarriage-dating-marrish.html', 'r', encoding='utf-8') as f:
    c = f.read()

target_old = '''                <div style="margin-top: 15px; padding: 18px; background: #fff; border-radius: 6px; box-shadow: 0 1px 4px rgba(0,0,0,0.05); text-align: center;">
                    <h3 style="font-size: 1.1rem; color: #d63384; margin-top: 0;">Pappy（パピー）｜カレンダーですぐ会えるマッチングサービス</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6; text-align: left; margin-bottom: 15px;">カレンダー機能ですぐに会える日がわかり、シークレットモードで身バレを防ぎながら気になる相手だけと出会えます。まずは自分のペースで、新しい出会いを始めてみてください。</p>
                    <p style="font-size: 0.8rem; color: #888; margin-bottom: 8px;">※本記事で紹介するPappyは18歳未満の方はご利用いただけません（18禁・PR）。</p>
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGXIL+F1SQJ6+22QA+NTJWY" rel="nofollow" style="display: inline-block; background: #d63384; color: #fff; text-decoration: none; padding: 12px 30px; border-radius: 6px; font-weight: bold; font-size: 1rem;">Pappyで気になる相手と出会う（18禁・PR）</a>
                    <p style="font-size: 0.8rem; color: #888; margin-top: 8px;">※18歳未満の方はご利用いただけません。月額3,400円〜の有料プランがあります。料金の詳細は公式ページでご確認ください。※このリンクは広告（PR）です。</p>
                </div>'''

target_new = '''                <div style="margin-top: 15px; padding: 18px; background: #fff; border-radius: 6px; box-shadow: 0 1px 4px rgba(0,0,0,0.05); text-align: center;">
                    <h3 style="font-size: 1.1rem; color: #d63384; margin-top: 0;">Pappy（パピー）｜カレンダーですぐ会えるマッチングサービス</h3>
                    <p style="font-size: 0.9rem; color: #555; line-height: 1.6; text-align: left; margin-bottom: 15px;">カレンダー機能ですぐに会える日がわかり、シークレットモードで身バレを防ぎながら気になる相手だけと出会えます。まずは自分のペースで、新しい出会いを始めてみてください。</p>
                    <p style="font-size: 0.8rem; color: #888; margin-bottom: 8px;">※本記事で紹介するPappyは18歳未満の方はご利用いただけません（18禁・PR）。</p>
                    <a href="https://px.a8.net/svt/ejp?a8mat=4BGXIL+F1SQJ6+22QA+NTJWY" rel="nofollow" style="display: inline-block; background: #d63384; color: #fff; text-decoration: none; padding: 12px 30px; border-radius: 6px; font-weight: bold; font-size: 1rem;">Pappyで気になる相手と出会う（18禁・PR）</a>
                    <p style="font-size: 0.8rem; color: #888; margin-top: 8px;">※18歳未満の方はご利用いただけません。月額3,400円〜の有料プランがあります。料金の詳細は公式ページでご確認ください。※このリンクは広告（PR）です。</p>
                    <p style="font-size: 0.82rem; color: #c2185b; background: #fff0f5; padding: 8px 12px; border-radius: 6px; margin: 12px 0 0; text-align: left; line-height: 1.5;">※Pappyはスマートフォン専用サービスです。パソコンからはご利用いただけませんので、スマートフォンよりアクセスしてください。</p>
                </div>

                <!-- パソコンで見ている方向けの案内 -->
                <div style="margin-top: 20px; padding: 18px; background: #fdf7f9; border: 1px dashed #d63384; border-radius: 6px; text-align: left;">
                    <span style="font-size: 0.75rem; color: #fff; background: #6f42c1; padding: 2px 8px; border-radius: 4px; font-weight: bold;">PR パソコンでご覧の方へ</span>
                    <h3 style="font-size: 1rem; color: #333; margin: 10px 0 8px;">パソコンで見ている方はこちら</h3>
                    <p style="font-size: 0.88rem; color: #555; line-height: 1.6; margin: 0 0 12px;">パソコンから婚活を進めたい方は、複数の結婚相談所をまとめて比較できる『結婚相談所比較ネット』の無料資料請求もおすすめです。自分に合う相談所を診断して、パンフレットをまとめて自宅に取り寄せることができます。</p>
                    <div style="text-align: center;">
                        <a href="https://px.a8.net/svt/ejp?a8mat=4BGVY1+3MZN4I+1PJA+2BCWEQ" rel="nofollow sponsored" style="display: inline-block; background: #6f42c1; color: #fff; text-decoration: none; padding: 10px 24px; border-radius: 6px; font-weight: bold; font-size: 0.92rem;">結婚相談所比較ネットで無料資料請求する（PR）</a>
                    </div>
                </div>'''

if target_old in c:
    c = c.replace(target_old, target_new)
    with open('posts/remarriage-dating-marrish.html', 'w', encoding='utf-8') as f:
        f.write(c)
    print('Updated successfully.')
else:
    print('Error: target_old not found in file.')
