#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
テーマ別お悩み相談室（積み立て形式）の更新スクリプト
yml実行時または手動実行時に、各テーマページに新しいお悩み相談（悩み＋ゆい姉さんの回答）を
自動追加し、HTMLを最新状態でレンダリング（積み立て）します。
"""

import os, json, re, hashlib, random, urllib.request, ssl, time
from datetime import datetime, timezone, timedelta

# --- Gemini API Models to Rotate ---
# Gemini 1.5系は完全廃止済みのため使用禁止。最新対応モデルをローテーション
GEMINI_MODELS = [
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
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

BASE_URL = "https://yui-love.vercel.app/"
DATA_FILE = "data/special_pages_data.json"
TEMPLATES_DEF = [
    {
        "id": "unrequited-love",
        "file": "unrequited-love.html",
        "title": "片思いの悩み専門相談室｜彼の本音・アプローチ・諦めどきをゆい姉さんが解説",
        "short_title": "片思い専門相談室",
        "h1": "片思いの悩み専門相談室",
        "lead": "「目が合うだけで一日中幸せ」「でも、LINEの一言で不安で胸が締め付けられる…」――片思いは一番切なく、一番愛おしい時間です。彼の態度に隠された脈あり・脈なしサインから、自然に距離を縮めるアプローチ、どうしても辛い時の心の処方箋まで、ゆい姉さんが毎日届くお便りに一つひとつ丁寧に答えていきます。",
        "desc": "片思いに悩む女性のための専門相談室。LINEの返信、脈ありサインの見分け方、職場での片思いやアプローチ方法まで、恋愛カウンセラー・ゆい姉さんが毎日回答を積み立て解説します。",
        "badge": "片思い・恋の予感",
        "consultations_pool": [
            {
                "persona": "20代前半・会社員",
                "question": "職場の同期に片思い中です。業務連絡のついでに少し雑談をする程度なのですが、プライベートのLINEを聞く自然な口実が見つかりません。どうすれば警戒されずに連絡先を交換できますか？",
                "summary": "共通の話題や仕事のお礼をフックにして、「もっと詳しく教えてほしい」と軽く頼る姿勢を見せるのが一番自然です。",
                "answer": "連絡先を聞くこと自体を重く捉えず、「この前おすすめしてくれたお店、今度行ってみたいからURL送って！」「今日の資料作成助かったから、お礼にスタンプ送らせて」など、日常の自然な流れを理由にしましょう。男性は『頼られる』ことに喜びを感じるので、軽い相談やおすすめを聞くスタンスが効果的ですよ。",
                "action": "相手の趣味や得意分野について質問し、「LINEで写真やリンク教えてほしい」と自然に繋げる。"
            },
            {
                "persona": "20代後半・公務員",
                "question": "いい雰囲気だと思っていた彼からのLINE返信が、急に半日〜1日以上空くようになりました。追いLINEをするのは重いと分かっていますが、脈なしになってしまったのかと不安で夜も眠れません。",
                "summary": "返信ペースの変化は「脈なし」ではなく「日常の安心感」や「仕事の多忙」のサイン。焦らず同じペースで構えるのが大人の余裕です。",
                "answer": "初期のラリーが落ち着くと、男性は無理に早く返すモードから、自分の生活リズムに合わせたモードへと戻ります。ここで不安になって追いLINEを重ねると、義務感を与えてしまいます。あえてあなたも返信を急がず、自分の時間を楽しむ姿勢を見せることで、彼の『追いたい本能』を再び刺激できますよ。",
                "action": "スマホを手元から離して入浴や読書に集中し、彼からの返信が来てもすぐに既読をつけず数時間置く。"
            },
            {
                "persona": "30代前半・看護師",
                "question": "何度か二人で飲みに行き、ご馳走もしてくれて手も繋いできたのに、一向に『付き合おう』と言ってくれません。都合のいい関係になってしまう前に、彼の本気度を確かめる方法はありますか？",
                "summary": "夜のお酒デートではなく『休日の昼デート』を提案して、彼の真剣な投資度を測りましょう。",
                "answer": "お酒の席や夜の雰囲気では、男性は好意を気軽に表現しやすいもの。本気度を見極めるなら『今度の週末、昼間に気になるカフェ（または展示会）に行かない？』と誘ってみてください。休日の貴重な時間を割いて、シラフであなたと向き合ってくれるかどうかが、本命への第一関門です。",
                "action": "夜の誘いを一度だけ「その日は予定があるの、代わりに今度の日曜の昼間はどう？」と爽やかに振り替える。"
            },
            {
                "persona": "20代半ば・アパレル勤務",
                "question": "合コンで知り合った彼とLINEが続いていますが、いつも私から話題を振ってばかりで、彼からの質問があまりありません。話を広げようとしてくれないのは興味がないからでしょうか？",
                "summary": "男性はもともとLINEでの雑談や質問が苦手な生き物。文字ではなく『直接会って話す』場にシフトしましょう。",
                "answer": "メッセージでの質問が少ないからといって、脈なしと決めつけるのは早計です。単に文章でのやり取りが億劫な男性は非常に多いです。LINEで盛り上がろうと頑張るより、『この話、すごく面白いから今度会った時にゆっくり聞かせて！』と、対面で会う約束へと繋げてしまいましょう。",
                "action": "文章量を彼の長さに合わせ、疑問文でのやり取りを一度ストップして様子を見る。"
            },
            {
                "persona": "30代前半・事務職",
                "question": "片思いが1年以上続いていて、友達以上恋人未満のポジションから抜け出せません。告白して今の心地いい関係が壊れるのが怖くて、一歩を踏み出せません。",
                "summary": "現状維持は緩やかなフェードアウトと同じ。『女友達』から『一人の魅力的な女性』へのギャップを見せましょう。",
                "answer": "今の関係が心地いいのは、彼にとって『失うリスクがない安全地帯』だからです。ずっとそばにいる安心感を与え続けると、男性は恋心を持ちにくくなります。いつもと違うファッションやメイクを試したり、他の予定を優先して少し距離を置くことで、『あれ、手が届かなくなるかも』という健全な焦りを生み出せます。",
                "action": "彼の誘いにいつでも即答せず、「ちょっと確認するね」と少し焦らす余白を作る。"
            },
            {
                "persona": "20代後半・IT企業勤務",
                "question": "年上の男性に片思いしています。大人の包容力がある素敵な方なのですが、私のことを単なる『妹分』や『可愛い後輩』としてしか見てくれていない気がします。恋愛対象として意識させるには？",
                "summary": "無邪気なリアクションの中に、ふとした『大人の女性の落ち着きや本音』を覗かせるギャップを演じましょう。",
                "answer": "年上男性は、年下女性の素直な笑顔や尊敬の眼差しに弱いです。ただし、それだけでは妹止まり。仕事への真剣な価値観を語ったり、彼のふとした弱音に『いつも頑張ってて尊敬します。たまには私にも甘えてくださいね』と母性を見せることで、守りたい対象から対等なパートナーへと昇格しますよ。",
                "action": "彼の前で何でも「すごーい！」で終わらせず、自分の考えを凛とした言葉で伝えてみる。"
            }
        ]
    },
    {
        "id": "cohabitation",
        "file": "cohabitation.html",
        "title": "同棲・おうちデートの悩み専門相談室｜家事分担・結婚へのステップを解説",
        "short_title": "同棲の悩み専門相談室",
        "h1": "同棲・おうちデートの悩み専門相談室",
        "lead": "一緒に暮らしているからこそ見えてくる価値観の違いやすれ違い。「好きだから同棲したのに、家事分担やお金のことでギクシャクしてしまう」「同棲が長引いて結婚の話が進まない…」そんなリアルな悩みに、心理学と大人の知恵を交えてゆい姉さんが解決策を提案します。",
        "desc": "同棲中のカップルや同棲準備中の女性のための相談室。家事分担、金銭管理、マンネリ防止から結婚への踏み切り方まで、ゆい姉さんが具体的なアドバイスを日々積み立て更新中。",
        "badge": "同棲・パートナーシップ",
        "consultations_pool": [
            {
                "persona": "20代後半・会社員（同棲半年）",
                "question": "同棲を始めて半年。彼が家事を全くやらず、脱いだ服もそのまま。注意すると不機嫌になるので結局私が全部やってしまい、ストレスが限界です。どうすれば自発的に動いてくれますか？",
                "summary": "『やってくれない不満』を責めるのではなく、家事を『見える化・担当固定化』して感謝をセットにしましょう。",
                "answer": "『もっと手伝って』という曖昧な言葉は男性には届きません。『ゴミ出しと食後の食器洗いだけお願いしたい』と業務を絞り込み、やってくれたら『すごく助かった、ありがとう！』と大げさに感謝するのがコツ。不機嫌になるのは責められたと感じるからです。任せた部分のやり方には口を出さない寛容さも持ちましょう。",
                "action": "今週末、美味しいご飯を食べながら『お互いがご機嫌で暮らすための作戦会議』として家事リストを一緒に作る。"
            },
            {
                "persona": "30代前半・専門職（同棲2年）",
                "question": "同棲して2年が経ちますが、結婚の話が一向に出てきません。居心地が良すぎて彼が現状に満足しているようです。このままダラダラ同棲を続けないための期限の決め方を教えてください。",
                "summary": "重く問い詰めるのではなく、更新月や年齢を節目にした『期限設定の対話』を爽やかに切り出しましょう。",
                "answer": "男性にとって同棲は『結婚のメリットを結婚せずに得られる状態』になりがち。これを打破するには期限が必要です。『次の賃貸更新（または私の◯歳の誕生日）までに、二人の将来についてどうするか決めたいな』と前向きに伝えましょう。逃げ道をなくすのではなく、二人の未来を前進させるためのリミットです。",
                "action": "感情的にならず、『一緒にいて幸せだからこそ、二人の未来をどう描いているか聞かせてほしい』と伝える。"
            },
            {
                "persona": "20代後半・事務（同棲1年）",
                "question": "同棲してからすっかり家族のようになってしまい、スキンシップや夜の営みが激減しました。お互い部屋着で過ごすことが当たり前になり、女性として見られていない気がして悲しいです。",
                "summary": "家の中での『日常の境界線』を引き直し、月1回の『外での待ち合わせデート』を取り入れましょう。",
                "answer": "毎日同じ空間にいると、どうしても神秘性や性的魅力は薄れます。家でも可愛い部屋着や良い香りを意識し、たまには外のカフェや駅で待ち合わせをして、お互いにおしゃれして出かけるデートを演出してください。『いつでも見られる存在』から、時々ドキッとさせる工夫を取り戻すことが特効薬です。",
                "action": "下着や部屋着を新調し、洗面所での着替えやお風呂上がりのスキンケアは彼の見えないところで行う。"
            },
            {
                "persona": "30代前半・営業（同棲1年半）",
                "question": "生活費の折半について悩んでいます。彼の方が収入が多いのに完全な5:5で割り勘にしており、日用品の細かい出費は私持ち。不公平感を感じていますが、お金の話をするのが気まずいです。",
                "summary": "不満を溜める前に『共通口座・共通財布ルール』を導入し、お金の管理をシステマチックにしましょう。",
                "answer": "お金のモヤモヤは同棲破局の最大の引き金になります。生活費用の口座を一つ作り、毎月決まった額（収入比率に応じた額、または固定額）を双方がそこに入金して、家賃・光熱費・日用品は全てそこから支払う仕組みを作りましょう。『あなたの使い方が不満』ではなく『将来のためにしっかり管理したい』と提案するのが成功の秘訣です。",
                "action": "家計簿アプリや共有シートを使い、現状かかっている固定費・変動費の数字を客観的に共有する。"
            },
            {
                "persona": "20代半ば・デザイナー（同棲3ヶ月）",
                "question": "一人になれる時間や空間がなくて息が詰まることがあります。彼がずっとリビングにいて話しかけてくるので、一人の時間が欲しいと言ったら傷つけてしまいそうで言えません。",
                "summary": "『あなたと離れたい』ではなく『自分を満たすための充電時間』として、笑顔で自分のテリトリーを確保しましょう。",
                "answer": "一人の時間を必要とするのは健全な人間関係の証拠です。『一人の時間が欲しい』とだけ言うと拒絶されたと感じてしまうので、『ちょっと本を読んだり集中したいから、1時間だけ自分の時間にするね！終わったら一緒にお茶しよう』と、終わりの時間と笑顔をセットにして伝えましょう。",
                "action": "イヤホンをつけて『集中タイム』の合図を作ったり、休日に別々の外出を楽しむ日を作る。"
            }
        ]
    },
    {
        "id": "office-romance",
        "file": "office-romance.html",
        "title": "社内恋愛・職場恋愛の悩み専門相談室｜秘密の恋とスマートな両立術",
        "short_title": "社内恋愛専門相談室",
        "h1": "社内恋愛・職場恋愛の悩み専門相談室",
        "lead": "毎日顔を合わせるからこそ、仕事と恋の境界線に悩む社内恋愛。「周囲にバレたらどうしよう」「上司・同僚・後輩への好意をどう伝えるべき？」「社内恋愛の嫉妬や別れた後の気まずさを避けたい」――働く女性の繊細な恋の悩みに、ゆい姉さんがプロの視点で寄り添います。",
        "desc": "社内恋愛・職場恋愛専門の相談室。同僚や上司との秘密の恋、職場でのスマートなアプローチ法、周囲にバレない振る舞いまで、ゆい姉さんが毎日寄せられる相談に具体的に回答します。",
        "badge": "社内恋愛・お仕事両立",
        "consultations_pool": [
            {
                "persona": "20代後半・メーカー総合職",
                "question": "同じプロジェクトの同僚と社内恋愛中です。会社では絶対に秘密にしていますが、彼が他の女性社員と楽しそうに雑談しているのを見るだけで嫉妬で仕事が手につきません。",
                "summary": "職場の彼は『パブリックな戦士』。職場での振る舞いは仕事の一環と割り切り、二人だけの特別感を夜に味わいましょう。",
                "answer": "職場での雑談やコミュニケーションは、彼にとって円滑に仕事を進めるための『防具』でありツールです。そこに女性としての嫉妬を持ち込むと、彼も仕事がやりづらくなり窮屈に感じてしまいます。『職場では私もプロ、彼もプロ』と心で唱え、退勤後のLINEやデートで思いきり可愛く甘えるのが、愛される社内恋愛の鉄則です。",
                "action": "就業中は彼を『頼れるビジネスパートナー』として客観視し、嫉妬しそうな時は深呼吸して自分のタスクに集中する。"
            },
            {
                "persona": "30代前半・企画職",
                "question": "直属の先輩（既婚ではなく独身の上司）に恋をしています。仕事の相談に乗ってもらううちに惹かれました。立場上、アプローチして関係が気まずくなったり評価に響くのが怖いです。",
                "summary": "まずは『最高の仕事仲間』として信頼を勝ち取り、社外のプライベートな時間でギャップを見せましょう。",
                "answer": "上司側の心理として、部下からのアプローチはセクハラ疑惑や人事評価のリスクを伴うため、非常に慎重になります。まずは業務でしっかり成果を出して『頼れる部下』になり、仕事が一段落したタイミングで『プロジェクトの打ち上げとして、個人的にごちそうさせてください！』と社外のサシ飲みに誘うのが最も安全でスマートです。",
                "action": "普段の職場では礼儀正しく敬語を徹底し、サシの場では仕事の話を早めに切り上げてプライベートの話題を楽しむ。"
            },
            {
                "persona": "20代半ば・事務職",
                "question": "社内恋愛していた彼と別れてしまいました。同じフロアで毎日顔を合わせなければならず、彼の姿を見るだけで胸が苦しくて会社に行くのが辛いです。どう振る舞うべきでしょうか？",
                "summary": "淡々と、しかし誰よりも爽やかに挨拶する『完璧な大人のマナー』で自分を守りましょう。",
                "answer": "別れた直後の職場は本当に過酷ですよね。でも、態度をあからさまに変えて無視したり暗い表情をすると、周囲に気を遣わせ、彼にも余計な気まずさを与えてしまいます。会った時は軽く笑顔で『お疲れ様です』と会釈するだけで十分。凛とした大人の女性で居続けることが、あなたの評判を守り、結果的に最大のプライド維持になります。",
                "action": "社内では徹底的に仕事に集中し、辛い感情は退勤後に親友や信頼できる場所で思いきり吐き出す。"
            },
            {
                "persona": "20代後半・金融事務",
                "question": "社内の彼と付き合って半年ですが、同僚から『最近あの二人怪しくない？』と噂され始めているようです。周囲にバレないための徹底した防衛策を教えてください。",
                "summary": "『出社・退社のタイミングを完全にズラす』『社内チャットに私情を挟まない』を徹底しましょう。",
                "answer": "社内恋愛がバレる原因の9割は、視線の交わし方と退勤時間の被り、そして社内チャットの文面の微妙な変化です。退勤時は必ず時間を30分以上ずらし、最寄り駅ではなく数駅離れた場所で合流すること。社内チャットでは他の同僚と同じトーンのビジネス敬語を貫いてください。二人の秘密を守り抜くスリルも楽しんでしまいましょう。",
                "action": "待ち合わせ場所は会社の最寄り駅やよく同僚が行く飲食店を徹底的に避け、プライベート空間を確保する。"
            }
        ]
    },
    {
        "id": "reconciliation",
        "file": "reconciliation.html",
        "title": "復縁・音信不通の悩み専門相談室｜彼の心理と後悔させない大人の接し方",
        "short_title": "復縁・音信不通専門相談室",
        "h1": "復縁・音信不通の悩み専門相談室",
        "lead": "「別れてから彼の存在の大きさに気づいた」「急にLINEが来なくなって音信不通に…」――過去の恋に縛られて苦しい時、焦って追いかけるのは逆効果。冷却期間の過ごし方、男性が思わず元カノを思い出す心理的トリガー、愛され女子として再会するためのステップを解説します。",
        "desc": "元彼との復縁や突然の音信不通に悩む女性のための専門相談室。冷却期間の置き方、連絡再開のきっかけ、男性心理に基づいた関係修復ステップをゆい姉さんが毎日積み立て解説します。",
        "badge": "復縁・関係修復",
        "consultations_pool": [
            {
                "persona": "20代後半・会社員（破局後1ヶ月）",
                "question": "喧嘩の勢いで別れてしまい、すぐに謝罪のLINEを送りましたが未読無視されています。別れて1ヶ月、今すぐにでも会いに行って謝りたいですが、どうすれば連絡が取れるようになりますか？",
                "summary": "今動くのは傷口を広げるだけ。最低3ヶ月の『沈黙（冷却期間）』を貫き、感情のリセットを待ちましょう。",
                "answer": "別れた直後の男性は、あなたへの不満や解放感、感情的な疲れでバリアを張っています。この状態で謝罪や長文LINEを送っても『重い・面倒』と感じさせるだけ。男性は時間が経つと悪い記憶が薄れ、楽しかった思い出を美化する生き物です。完全に沈黙し、彼の心に『あれ、連絡来ないな』という寂しさを芽生えさせることが復縁への唯一の道です。",
                "action": "SNSの更新や彼への連絡を一切断ち、ヘアスタイルやメイクを変えて新しい自分磨きに没頭する。"
            },
            {
                "persona": "30代前半・医療事務（破局後半年）",
                "question": "別れて半年が経ち、冷却期間を置きました。そろそろ連絡を再開したいのですが、重くならず、自然に返信をもらえる最初のメッセージの文面を教えてください。",
                "summary": "用件は『短文・気軽・質問形式』。過去の恋愛話には一切触れず、相手の得意分野を質問しましょう。",
                "answer": "『元気？最近どう？』などの曖昧なLINEや、過去への未練を感じさせる文面は絶対にNGです。『◯◯くんが詳しいパソコンのことでちょっと教えてほしくて！』『前に教えてもらったお店の近くにいるんだけど、あそこのおすすめ何だっけ？』など、彼が返信しやすいライトな用件で送りましょう。返信が来てもすぐに食いつかず、爽やかにラリーを終えるのがコツです。",
                "action": "2〜3行の短い用件メッセージを休日の夕方など相手がリラックスしている時間帯に送る。"
            },
            {
                "persona": "20代半ば・美容部員（音信不通3週間）",
                "question": "付き合って3ヶ月の彼から、突然LINEの返信が途絶えて3週間が経ちました。未読のままブロックされているのかもわかりません。自然消滅を狙っているのでしょうか？",
                "summary": "音信不通は『相手の誠実さの欠如』。白黒つけようと追わず、期限を決めてあなたの心の主導権を取り戻しましょう。",
                "answer": "話し合いから逃げて音信不通にする男性は、罪悪感と対決への恐怖から逃げている状態です。ここで鬼電や長文メッセージを送るとさらに殻に閉じこもります。『あと1週間待って連絡がなければ、こちらから心の中でサヨナラを決める』とリミットを定めましょう。不誠実な態度をとる男性に振り回される必要はありません、あなたはもっと大切にされるべき存在です。",
                "action": "最後に一度だけ『落ち着いたら連絡してね、お仕事応援してるよ』と短く送ったら、スマホを伏せて日常に戻る。"
            },
            {
                "persona": "20代後半・教育関係（破局後3ヶ月）",
                "question": "元彼とSNSで相互フォローのままです。彼のストーリーを見ると新しい生活を楽しんでいるようで胸が痛みます。私のストーリーを見ている形跡もあるのですが、彼の心理は何でしょうか？",
                "summary": "ストーリーを見るのは単なる『暇つぶしと生存確認』。SNS上で充実したポジティブな姿だけを静かに見せましょう。",
                "answer": "男性が元カノのSNSを見るのは、深い復縁願望というよりは『今どうしてるかな』という気軽な好奇心であることがほとんど。ここで病み投稿や彼への当てつけを書くのは最大の悪手です。仕事や趣味を楽しみ、美しく輝いている姿をさりげなくアップすることで、『逃した魚は大きかったかも』という後悔を引き起こすことができます。",
                "action": "愚痴や未練はSNSに一切書かず、笑顔の写真や趣味の充実した風景を月に数回だけ投稿する。"
            }
        ]
    }
]

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading {DATA_FILE}: {e}")
    return {t["id"]: [] for t in TEMPLATES_DEF}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def call_gemini_api_special(prompt, system_instruction=None):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    model_pool = list(GEMINI_MODELS)
    random.shuffle(model_pool)
    if "gemini-2.0-flash" in model_pool:
        model_pool.remove("gemini-2.0-flash")
        model_pool.insert(0, "gemini-2.0-flash")

    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.85, "topP": 0.95, "maxOutputTokens": 1024}
    }
    if system_instruction:
        payload["systemInstruction"] = {"parts": [{"text": system_instruction}]}

    data = json.dumps(payload).encode("utf-8")
    context = ssl._create_unverified_context()

    for model_candidate in model_pool[:4]:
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
                        print(f"accumulate_special_pages: Generated with Gemini model: {model_candidate}")
                        return text
        except Exception as e:
            print(f"accumulate_special_pages: Gemini API ({model_candidate}) failed: {e}")
            time.sleep(1.0)
    return None

def generate_consultation_entry(theme_def, existing_entries, target_date_str):
    consultation_id = f"{theme_def['id']}-{len(existing_entries) + 1}"
    
    # Try generating fresh unique consultation via Gemini if API key available
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if api_key:
        sys_inst = (
            "あなたは恋愛相談室の「ゆい姉さん」です。大人の魅力と包容力を持つプロの恋愛カウンセラーとして、"
            "読者からのリアルな相談と、男性心理や恋愛心理学を踏まえた的確で温かいアドバイスを純粋なJSONで返してください。"
            "テンプレート的な使い回し文は禁止です。"
        )
        prompt = f"""テーマ: '{theme_def['h1']}'
このテーマに関する、読者からのリアルなお悩み相談とゆい姉さんの回答を1件作成してください。

以下のキーを持つ純粋なJSONオブジェクトのみを出力してください:
{{
  "persona": "相談者の属性（例: 20代後半・会社員、30代前半・看護師など）",
  "question": "相談者からの具体的でリアルなお悩み（120〜200文字程度）",
  "summary": "回答の核心・結論を一言で（40〜70文字程度）",
  "answer": "ゆい姉さんからの温かく実践的なアドバイス本文（180〜260文字程度）",
  "action": "相談者が今すぐ実践できる具体的なアクション1行（40〜70文字程度）"
}}"""
        gemini_res = call_gemini_api_special(prompt, sys_inst)
        if gemini_res:
            try:
                cleaned = gemini_res.strip()
                if cleaned.startswith("```"):
                    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
                    cleaned = re.sub(r"\s*```$", "", cleaned)
                data = json.loads(cleaned)
                return {
                    "id": consultation_id,
                    "date": target_date_str,
                    "persona": data.get("persona", "20代・女性"),
                    "question": data.get("question", ""),
                    "summary": data.get("summary", ""),
                    "answer": data.get("answer", ""),
                    "action": data.get("action", "")
                }
            except Exception as e:
                print(f"Failed to parse Gemini output: {e}")

    # Fallback pool
    pool = theme_def["consultations_pool"]
    idx = len(existing_entries) % len(pool)
    base = pool[idx]
    
    return {
        "id": consultation_id,
        "date": target_date_str,
        "persona": base["persona"],
        "question": base["question"],
        "summary": base["summary"],
        "answer": base["answer"],
        "action": base["action"]
    }

def render_html_page(theme_def, entries):
    exact_url = f"{BASE_URL}{theme_def['file']}"
    
    # Build list of Q&A cards
    cards_html = []
    # Newest first
    sorted_entries = sorted(entries, key=lambda x: x["date"], reverse=True)
    
    for item in sorted_entries:
        card = f"""
            <article class="qa-card" id="{item['id']}">
                <div class="qa-header">
                    <span class="qa-badge">{theme_def['badge']}</span>
                    <span class="qa-date">相談日：{item['date']}</span>
                    <span class="qa-persona">相談者：{item['persona']}</span>
                </div>
                <div class="qa-question-box">
                    <h3 class="qa-q-title"><span class="q-icon">Q</span> ご相談内容</h3>
                    <p class="qa-q-text">{item['question']}</p>
                </div>
                <div class="qa-answer-box">
                    <div class="qa-yui-header">
                        <img src="yuichibi.png" alt="ゆい姉さん" class="qa-yui-avatar">
                        <div class="qa-yui-meta">
                            <span class="qa-yui-name">ゆい姉さんからのアドバイス</span>
                            <span class="qa-yui-role">恋愛カウンセラー</span>
                        </div>
                    </div>
                    <div class="qa-summary-highlight">
                        <strong>【結論・核心ポイント】</strong><br>
                        {item['summary']}
                    </div>
                    <p class="qa-a-text">{item['answer']}</p>
                    <div class="qa-action-tip">
                        <strong>💡 今すぐできる具体的アクション：</strong>
                        <span>{item['action']}</span>
                    </div>
                </div>
            </article>
        """
        cards_html.append(card)
        
    qa_list_rendered = "\n".join(cards_html) if cards_html else "<p style='text-align:center; padding:40px;'>本日のお便りを準備中です...</p>"
    
    # Other special pages links
    other_links = []
    for other in TEMPLATES_DEF:
        if other["id"] != theme_def["id"]:
            other_links.append(f'<li><a href="{other["file"]}">{other["short_title"]}</a></li>')
    other_links_html = "\n                ".join(other_links)

    # Build FAQ JSON-LD schema for SEO/AI-SEO
    faq_items = []
    for item in sorted_entries[:15]: # top 15 newest for schema
        faq_items.append({
            "@type": "Question",
            "name": f"{item['persona']}からの相談：{item['question'][:40]}...",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": f"{item['summary']} {item['answer']}"
            }
        })
        
    schema_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": f"{exact_url}#webpage",
                "url": exact_url,
                "name": theme_def["title"],
                "description": theme_def["desc"],
                "inLanguage": "ja",
                "isPartOf": {
                    "@type": "WebSite",
                    "@id": f"{BASE_URL}#website",
                    "name": "ゆい姉さんの恋愛相談室",
                    "url": BASE_URL
                },
                "author": {
                    "@type": "Person",
                    "name": "ゆい姉さん",
                    "url": f"{BASE_URL}profile.html",
                    "jobTitle": "恋愛カウンセラー"
                }
            },
            {
                "@type": "FAQPage",
                "@id": f"{exact_url}#faq",
                "mainEntity": faq_items
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{exact_url}#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "ホーム",
                        "item": BASE_URL
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": theme_def["short_title"],
                        "item": exact_url
                    }
                ]
            }
        ]
    }
    schema_json_str = json.dumps(schema_graph, ensure_ascii=False, indent=2)

    total_count = len(sorted_entries)
    latest_update = sorted_entries[0]["date"] if sorted_entries else datetime.now().strftime("%Y年%m月%d日")

    html = f"""<!DOCTYPE html>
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
    <title>{theme_def["title"]}</title>
    <meta name="description" content="{theme_def["desc"]}">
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
    <meta property="og:title" content="{theme_def["title"]}">
    <meta property="og:description" content="{theme_def["desc"]}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{exact_url}">
    <meta property="og:image" content="https://yui-love.vercel.app/yui.png">

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{theme_def["title"]}">
    <meta name="twitter:description" content="{theme_def["desc"]}">
    <meta name="twitter:image" content="https://yui-love.vercel.app/yui.png">

    <!-- 構造化データ：CollectionPage + FAQPage + BreadcrumbList -->
    <script type="application/ld+json">
{schema_json_str}
    </script>

    <link rel="stylesheet" href="style.css">
    <style>
        .special-lead {{
            background: #ffffff;
            border-radius: 18px;
            padding: 24px;
            margin-bottom: 25px;
            border: 2px solid #ffdbe7;
            box-shadow: 0 4px 15px rgba(214, 51, 132, 0.05);
        }}
        .special-stat-box {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #fff0f5;
            padding: 12px 20px;
            border-radius: 12px;
            margin-top: 15px;
            font-size: 0.9rem;
            color: #d63384;
            font-weight: bold;
        }}
        .qa-card {{
            background: #ffffff;
            border-radius: 18px;
            padding: 25px;
            margin-bottom: 30px;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.05);
            border: 1px solid #fce4ec;
            transition: transform 0.2s;
        }}
        .qa-card:hover {{
            transform: translateY(-2px);
        }}
        .qa-header {{
            display: flex;
            align-items: center;
            gap: 10px;
            flex-wrap: wrap;
            margin-bottom: 15px;
            border-bottom: 1px dashed #f8bbd0;
            padding-bottom: 10px;
            font-size: 0.85rem;
        }}
        .qa-badge {{
            background: #d63384;
            color: white;
            padding: 3px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: bold;
        }}
        .qa-date {{
            color: #888;
        }}
        .qa-persona {{
            color: #555;
            font-weight: bold;
        }}
        .qa-question-box {{
            background: #fffafc;
            border-left: 4px solid #ff80ab;
            padding: 15px;
            border-radius: 0 12px 12px 0;
            margin-bottom: 20px;
        }}
        .qa-q-title {{
            margin: 0 0 8px 0;
            font-size: 1.05rem;
            color: #c2185b;
            display: flex;
            align-items: center;
            gap: 6px;
        }}
        .q-icon {{
            background: #c2185b;
            color: white;
            width: 22px;
            height: 22px;
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8rem;
            font-weight: bold;
        }}
        .qa-q-text {{
            margin: 0;
            line-height: 1.7;
            color: #444;
            white-space: pre-wrap;
        }}
        .qa-answer-box {{
            background: #ffffff;
            padding-top: 5px;
        }}
        .qa-yui-header {{
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }}
        .qa-yui-avatar {{
            width: 45px;
            height: 45px;
            border-radius: 50%;
            border: 2px solid #ffb2cc;
            object-fit: cover;
        }}
        .qa-yui-meta {{
            display: flex;
            flex-direction: column;
        }}
        .qa-yui-name {{
            font-weight: bold;
            color: #d63384;
            font-size: 0.95rem;
        }}
        .qa-yui-role {{
            font-size: 0.75rem;
            color: #888;
        }}
        .qa-summary-highlight {{
            background: #fff4f8;
            border: 1px solid #ffd1dc;
            padding: 12px 16px;
            border-radius: 10px;
            color: #9c27b0;
            margin-bottom: 12px;
            line-height: 1.6;
            font-size: 0.95rem;
        }}
        .qa-a-text {{
            line-height: 1.8;
            color: #333;
            margin: 0 0 15px 0;
        }}
        .qa-action-tip {{
            background: #f3e5f5;
            border-radius: 8px;
            padding: 10px 14px;
            font-size: 0.9rem;
            color: #6a1b9a;
            line-height: 1.5;
        }}
        .special-nav-box {{
            background: #ffffff;
            border-radius: 15px;
            padding: 20px;
            margin-top: 40px;
            border: 1px solid #f8bbd0;
        }}
        .special-nav-box h3 {{
            color: #d63384;
            margin-top: 0;
            font-size: 1.1rem;
        }}
        .special-nav-box ul {{
            list-style: none;
            padding-left: 0;
            margin: 0;
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }}
        .special-nav-box li a {{
            display: inline-block;
            background: #fff0f5;
            color: #c2185b;
            padding: 8px 16px;
            border-radius: 20px;
            text-decoration: none;
            font-weight: bold;
            font-size: 0.9rem;
            border: 1px solid #f8bbd0;
            transition: all 0.2s;
        }}
        .special-nav-box li a:hover {{
            background: #d63384;
            color: white;
        }}
    </style>
</head>

<body>
    <div class="site-wrapper">
        <aside class="sidebar-left">
            <div class="yui-word"><strong>ゆい姉さん今日の一言</strong><br><span id="daily-msg">読み込み中...</span></div>
            <button class="omikuji-btn" onclick="drawOmikuji()">ゆい姉さんおみくじ</button>
            <div id="omikuji-result"
                style="margin-top:10px; font-size:0.85rem; color:#d63384; text-align:center; font-weight:bold;"></div>
            <div class="ad-container">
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
        </aside>

        <main class="post-container">
            <nav class="breadcrumb">
                <a href="index.html">ホーム</a> ＞ <span>{theme_def["short_title"]}</span>
            </nav>

            <header style="margin-bottom: 25px;">
                <h1 style="color: #d63384; font-size: 1.6rem; margin-bottom: 10px;">{theme_def["h1"]}</h1>
            </header>

            <section class="special-lead">
                <p style="margin: 0; line-height: 1.8; color: #444;">{theme_def["lead"]}</p>
                <div class="special-stat-box">
                    <span>💌 累計相談件数：{total_count}件</span>
                    <span>🕒 最終更新日：{latest_update}</span>
                </div>
            </section>

            <!-- 積み立てお悩み相談一覧 -->
            <section class="qa-stream-section">
                {qa_list_rendered}
            </section>

            <!-- 他の専門相談室への内部リンク -->
            <section class="special-nav-box">
                <h3>💖 他のテーマ別専門相談室を見る</h3>
                <ul>
                    {other_links_html}
                    <li><a href="archive.html">すべての相談アーカイブ</a></li>
                </ul>
            </section>

            <div class="back-area" style="margin-top: 35px; text-align: center;">
                <a href="index.html" class="back-link" style="color: #d63384; font-weight: bold; text-decoration: none;">← 相談室トップへ戻る</a>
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
            <a href="profile.html" class="bubble">ゆい姉さんのプロフィール</a>
            <img src="yui.png" alt="ゆい姉さん" class="yui-img">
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
</body>

</html>
"""
    with open(theme_def["file"], "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated {theme_def['file']} with {len(entries)} consultations.")

def accumulate_daily(add_per_theme=4):
    """
    毎日実行される関数：各テーマに4〜5件のお悩みを積み立て追加してHTMLを更新
    """
    data = load_data()
    now_jst = datetime.now(timezone(timedelta(hours=9)))
    today_str = now_jst.strftime("%Y年%m月%d日")

    for theme_def in TEMPLATES_DEF:
        tid = theme_def["id"]
        existing = data.get(tid, [])
        
        # Add new consultations
        for _ in range(add_per_theme):
            new_entry = generate_consultation_entry(theme_def, existing, today_str)
            existing.append(new_entry)
            
        data[tid] = existing
        # Render HTML
        render_html_page(theme_def, existing)

    save_data(data)
    print("Accumulation completed successfully.")

if __name__ == "__main__":
    accumulate_daily(add_per_theme=4)
