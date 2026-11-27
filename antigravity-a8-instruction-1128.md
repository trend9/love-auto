# 指示：ゆい姉さんの相談室 A8収益化 第1弾（記事執筆・組み込み・公開・インデックス）

このファイルを読んで、そのまま実行してください。モデルは Gemini 3.8 Flash Low のまま。課金ボタン（Enable Overages）は押さないこと。

## 0. 最初に必ずやること
- このプロジェクト（love-auto）は **gitの向き先が他のプロジェクトと違う**。push／デプロイの前に必ず `git remote -v` で向き先を確認し、確認した向き先を作業報告の冒頭に書くこと。向き先が想定と違ったら push せず報告して止まること。
- 読者に見える文面に「プレースホルダー」「差替用」「広告枠ID」「枠ID」等のメタ情報を絶対に入れないこと。

## 1. 使うA8リンク（承認済み17件・テキストリンク）
各リンクは `<a href="URL" rel="nofollow sponsored">自然な案内文</a>` の形で使うこと。URLは1文字も変えないこと。

- ココナラ電話占い（新規鑑定16,000円・主力）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2RFO2A+2PEO+BXYEA
- ココナラ占い＆お悩み相談（新規購入2,000円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+33XRRM+2PEO+1BO6EQ
- 結婚相談所Bridalチューリップ（入会40,000円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2W74WI+32P0+5YJRM
- 結婚相談所ヒーローマリッジ（入会30,000円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2P1XN6+4HMW+NTRMQ
- 結婚相談所エクセレンス青山（入会18,500円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+33CC5U+VO0+C7DWI
- リトマリ（入会15,000円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2XZFPU+5BUE+BWVTE
- メルティア（入会15,000円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2Z6AXE+5YZ6+5YJRM
- 結婚相談所比較ネット（資料請求3,800円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+3MZN4I+1PJA+2BCWEQ
- naco-do（無料面談2,500円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+3QK8R6+4HHW+5YRHE
- マリッシュ marrish（登録 女性1,980円／男性2,980円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+3HMQOI+3N2M+67C4I
- Photojoy（プラン購入500円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2FIZYQ+4HMW+5YJRM
- オトフィー（写真撮影10%）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2G4FKI+515E+5YRHE
- FUKUJOY（プラン購入1,500円）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2A63IQ+4HMW+HV7V6
- マッチングフォト（購入10%）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+36BI6Q+4MM2+5YJRM
- カラーによる心理診断（購入7%）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2ARJ4I+GE+61C2Q
- スピリチュアルジュエリーHariqua（購入10%）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2BCYQA+5N7K+5YJRM
- THE KISS（購入5%）: https://px.a8.net/svt/ejp?a8mat=4BGVY1+2BYEC2+1O28+I0SHE

## 2. 記事の方向性（絶対条件）
- 量産テンプレ相談記事は作らない。検索ボリュームのあるクエリ（悩み＋手段）をタイトルと見出しの軸にする。
- 構成は「悩みの言語化 → ゆい姉さんの本音回答 → 自分でできる対処 → どうしても一人で抱えきれない／本気で動きたいときの選択肢としてA8サービスを1〜3件だけ自然に紹介」。広告を並べる記事にしない。1記事に入れるA8リンクは原則3件まで。
- 全記事の冒頭にPR表記「本記事はプロモーションを含みます」を必ず入れる。
- 構造化データ・著者表記は必ず「ゆい姉さん」。既存記事にある「結姉さん」等の誤記を見つけたら直す。
- 断定表現の禁止：「必ず復縁できる」「絶対当たる」等は使わない。占いは「気持ちの整理に使うもの」と位置づける。

## 3. 第1弾で作る記事（新規7本）
1. **電話占いの使い方ハブ**（slug案: phone-fortune-guide）「彼の本音が知りたい・復縁で迷う夜に。電話占いの使い方と選び方」→ ココナラ電話占い（主役）＋ココナラ占い＆お悩み相談。既存の reconciliation.html／unrequited-love.html から内部リンクを張る。
2. **結婚相談所の選び方ハブ**（slug案: marriage-agency-guide）「30代の結婚の焦り、本気なら結婚相談所という選択」→ 結婚相談所比較ネット（主役）＋Bridalチューリップ＋naco-do。
3. **結婚相談所3社の個別紹介**（各1本）：Bridalチューリップ／ヒーローマリッジ／エクセレンス青山。それぞれ無料相談への導線を主役にし、ハブ（2）へ内部リンク。
4. **オンライン完結の結婚相談所**（1本）：リトマリ＋メルティア＋naco-do。「店舗に行く時間がない人向け」軸。
5. **マッチングアプリのプロフィール写真**（1本）：「いいねが増えないのは写真のせいかも」→ Photojoy（主役）＋オトフィー＋FUKUJOY＋マッチングフォト（この記事のみ4件可）。
6. **再婚・バツイチの婚活**（1本）：マリッシュ紹介を主役に、「再婚に理解のある出会い」軸。マリッシュの素材にR18表記がある点に注意し、サイト側の表現は健全に保つ。

## 4. 既存ページへの組み込み
- reconciliation.html（復縁ハブ）→ ココナラ電話占いのリンクを「一人で抱えきれないとき」節に1件。
- unrequited-love.html（片思いハブ）→ ココナラ占い＆お悩み相談を1件。
- cohabitation.html／office-romance.html は無理に広告を入れない（合う案件がないため）。
- 全ページ共通サイドバーの旧A8汎用バナー2枚（a8mat=3T8ZHQ…／3T909J…）は、今回の正規リンクに置き換えるか撤去する。置き換える場合はココナラ電話占い＋結婚相談所比較ネットの2件にする。

## 5. 公開とインデックス（ここまでが作業範囲）
1. 新規7本を作成し、data／sitemap.xml／トップ・アーカイブへの導線を更新。
2. git remote を確認したうえで、このリポジトリの正規フローで公開（push→Vercel反映）。
3. 本番（https://yui-love.vercel.app）で新規7本＋組み込みページを開き、表示・PR表記・A8リンクのhref（a8mat一致）を検証。
4. Google Search Console で新規7本＋更新したハブページのインデックス登録リクエスト（URL検査→インデックス登録をリクエスト）を実行。
5. 最後に報告：作成した記事URL一覧／組み込みページ一覧／git remoteの確認結果／本番検証結果／GSCリクエスト結果。できない項目があったら、できなかった理由を正直に書くこと（やったことにしない）。
