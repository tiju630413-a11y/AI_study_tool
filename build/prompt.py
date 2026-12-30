# プロンプト作成の道具のデータ
# ---------- 文章 ----------
ROLES = ['研修の講師', '新人にやさしい先輩', 'SAP のコンサルタント', '編集者', '校閲者', '法務の確認役', 'データの分析者', '翻訳者', '企画の担当', '情報システムの担当']
TASKS = [('要約して', 'まとめる'), ('下書きを作って', '作る'), ('わかりやすく説明して', '説明'), ('比べて', '比べる'), ('案をたくさん出して', '案'), ('誤りと分かりにくい所を直して', '直す'), ('表にまとめて', '表'), ('理解を確かめる問題を作って', '問題'), ('翻訳して', '翻訳'), ('手順書にして', '手順'), ('抜けと矛盾を指摘して', 'レビュー')]
READERS = ['新入社員', '同じ部署の人', '上司・経営層', 'お客さま', '専門家', '一般の人']
FORMATS = [('bul', '箇条書き'), ('tbl', '表'), ('par', '文章（段落）'), ('head', '見出しつき'), ('mail', 'メールの形'), ('step', '番号つきの手順'), ('json', 'JSON')]
LENS = [('s', '短く（3〜5行）'), ('m', 'ふつう'), ('l', 'くわしく')]
TONES = ['ていねい', 'やさしく', '簡潔に', '説得力のある']
CHECKS = [
  ('cite', '答えの根拠は、渡した資料のどこかを示して', '根拠を資料から示させる'),
  ('idk', 'わからないこと・資料にないことは「わかりません」と書いて', 'わからないときは言わせる'),
  ('guess', '推測で書く所は「推測」と明記して', '推測を区別させる'),
  ('term', '専門用語には短い説明をつけて', '用語に説明'),
  ('num', '数字・日付・固有名詞は資料のとおりにして、変えないで', '数字を変えさせない'),
  ('anon', '個人名・会社名は出さないで', '個人名を出さない'),
  ('ask', '足りない情報があれば、作る前に質問して', '先に質問させる'),
]
# 仕事での使い方の例（テンプレート）
TPL = [
  dict(id='t_kenshu', name='研修の目次を作る', scene='研修・教育', role='研修の講師', task='下書きを作って', reader='新入社員', fmt='head', len='m', tone='やさしく',
       ctx='新入社員向けの「SAP の基本操作」研修（2時間）の目次を作りたい。ねらいは、画面の見方と、まちがえたときに自分で調べられること。', mat='', ex='', chk=['ask', 'term'],
       why='役割・読み手・ねらいを書くと、レベルの合った目次になる。いきなり本文でなく、目次→確認→章ごとの本文（プロンプトの連鎖）にすると直しやすい。', care='社内の固有の手順は、あとで必ず人が確かめる。', cards=['prompt', 'agentpat']),
  dict(id='t_quiz', name='研修の確認クイズを作る', scene='研修・教育', role='研修の講師', task='理解を確かめる問題を作って', reader='新入社員', fmt='tbl', len='m', tone='やさしく',
       ctx='研修のあとに、理解を確かめる4択の問題を5問作りたい。答えと、なぜその答えかの説明もほしい。', mat='（ここに研修の資料の本文を貼る）', ex='問題：〜　選択肢：A〜D　答え：B　説明：〜', chk=['cite', 'num'],
       why='資料を渡して「資料のどこから出したか」を示させると、資料にないことを問題にしにくい。例の形を見せると表の形がそろう。', care='まちがった答えが「正解」になっていないか、必ず人が解いて確かめる。', cards=['fewshot', 'halluc']),
  dict(id='t_minutes', name='議事録をまとめる', scene='会議', role='編集者', task='要約して', reader='同じ部署の人', fmt='head', len='m', tone='簡潔に',
       ctx='会議のメモから議事録を作りたい。「決まったこと」「宿題（だれが・いつまで）」「次回までに確かめること」に分けてほしい。', mat='（ここに会議のメモを貼る）', ex='', chk=['num', 'idk', 'anon'],
       why='分けたい見出しを先に書くと、抜けが減る。メモにない宿題を作らないよう「わからないは、わからない」と書かせる。', care='社外の人の名前や未公開の情報は、社内の認められた AI だけで扱う。', cards=['prompt', 'leak']),
  dict(id='t_mail', name='メールの返信の下書き', scene='連絡', role='新人にやさしい先輩', task='下書きを作って', reader='お客さま', fmt='mail', len='s', tone='ていねい',
       ctx='お客さまから納期の問い合わせが来た。今は確認中で、明日の15時までに回答すると伝えたい。', mat='（ここに相手のメールを貼る。名前や社名は A社・Bさん に置きかえる）', ex='', chk=['anon'],
       why='伝えたいこと（確認中・回答の期限）を自分で決めてから頼むと、AI が約束を作り出さない。', care='送る前に、日付・名前・約束の内容を人が確かめる。', cards=['prompt', 'leak']),
  dict(id='t_review', name='設計書・仕様書のレビュー', scene='開発・導入', role='SAP のコンサルタント', task='抜けと矛盾を指摘して', reader='専門家', fmt='tbl', len='l', tone='簡潔に',
       ctx='追加開発の機能の設計書をレビューしてほしい。観点は、例外のときの動き、権限、移送、テストのしかた、性能。', mat='（ここに設計書を貼る）', ex='', chk=['cite', 'guess', 'ask'],
       why='観点を並べると、見落としが減る。指摘ごとに「設計書のどこか」を示させると、確かめやすい。', care='AI の指摘は「候補」。採るかどうかは担当者が決める。', cards=['longdoc', 'factcheck']),
  dict(id='t_sap', name='SAP の調べもの', scene='開発・導入', role='SAP のコンサルタント', task='わかりやすく説明して', reader='新入社員', fmt='step', len='m', tone='やさしく',
       ctx='S/4HANA で、購買依頼から発注を作る流れを、新人向けに手順で説明したい。トランザクションやアプリの名前もつけてほしい。', mat='', ex='', chk=['idk', 'guess', 'term'],
       why='版や画面は会社でちがうので、推測を区別させる。手順の形を指定すると、そのまま研修に使いやすい。', care='トランザクションやアプリの名前は、SAP の公式のヘルプと自社の環境で必ず確かめる。', cards=['halluc', 'factcheck', 'ground']),
  dict(id='t_sum', name='長い資料を要約する（根拠つき）', scene='読む', role='データの分析者', task='要約して', reader='上司・経営層', fmt='bul', len='s', tone='簡潔に',
       ctx='長い報告書を、上司が1分で読める要点にしたい。要点ごとに、元の資料のどこに書いてあるかも示してほしい。', mat='（ここに資料を貼る。いくつかなら「資料1」「資料2」と区切る）', ex='', chk=['cite', 'num'],
       why='長い資料は先に、質問は最後に。根拠の場所を示させると、まちがいを見つけやすい。', care='数字は元の資料と照らす。', cards=['longdoc', 'ground']),
  dict(id='t_excel', name='表計算の式を作る', scene='データ', role='データの分析者', task='わかりやすく説明して', reader='同じ部署の人', fmt='step', len='m', tone='簡潔に',
       ctx='Excel で、A列の日付ごとに、C列の金額の合計を出す式がほしい。式の意味も1行で説明して。', mat='（列の名前と、データの例を2〜3行。本物の金額や顧客名は入れない）', ex='', chk=['ask'],
       why='列の名前と例を見せると、式がそのまま使える形になる。', care='小さなデータで、答えが合うか必ず試す。', cards=['fewshot', 'factcheck']),
  dict(id='t_proof', name='文章を校正する', scene='書く', role='校閲者', task='誤りと分かりにくい所を直して', reader='一般の人', fmt='tbl', len='m', tone='ていねい',
       ctx='社内報の記事を校正してほしい。誤字・脱字、意味が二通りに読める所、長すぎる文を、直す前と直した後の表で示して。', mat='（ここに文章を貼る）', ex='', chk=['num'],
       why='「直す前と後の表」と形を指定すると、どこを直したかが一目でわかる。', care='固有名詞や数字は、AI に直させない（変えないで、と書く）。', cards=['prompt']),
  dict(id='t_trans', name='英語のメールを訳す・書く', scene='連絡', role='翻訳者', task='翻訳して', reader='専門家', fmt='par', len='m', tone='ていねい',
       ctx='海外のパートナーからの英語のメールを日本語に訳し、そのあと、ていねいな英語の返信の下書きを作って。返信では、来週の会議の日程を2案出したい。', mat='（ここにメールを貼る）', ex='', chk=['num', 'term'],
       why='訳と返信を分けて頼むと、それぞれの品質が上がる。日程などは自分で決めた案を書く。', care='契約や金額にかかわる内容は、訳を人が確かめる。', cards=['prompt', 'agentpat']),
  dict(id='t_idea', name='アイデアを出してしぼる', scene='企画', role='企画の担当', task='案をたくさん出して', reader='同じ部署の人', fmt='tbl', len='m', tone='簡潔に',
       ctx='部署の業務で AI を試す候補を20個出し、そのあと「効果」「始めやすさ」「リスク」の3つで点をつけて、上位5つを選んで。', mat='（部署の主な業務を箇条書きで）', ex='', chk=['guess'],
       why='まず広げて、次に基準でしぼる、の2段階にすると、偏りの少ない案になる。基準を先に書くのが評価の考え方。', care='点数は AI の目安。最後は人が話し合って決める。', cards=['eval', 'agentpat']),
  dict(id='t_manual', name='手順書（マニュアル）を作る', scene='書く', role='情報システムの担当', task='手順書にして', reader='新入社員', fmt='step', len='l', tone='やさしく',
       ctx='新しく入った人向けに、パソコンの初期設定の手順書を作りたい。つまずきやすい所には「注意」をつけて。', mat='（ここに作業のメモを貼る）', ex='', chk=['ask', 'idk'],
       why='読み手と目的を書くと、レベルの合った手順になる。メモにない手順を作らせないのが大事。', care='実際に手順どおりにやってみて確かめる。', cards=['prompt', 'factcheck']),
  dict(id='t_easy', name='専門の話をやさしく説明する', scene='研修・教育', role='新人にやさしい先輩', task='わかりやすく説明して', reader='新入社員', fmt='par', len='m', tone='やさしく',
       ctx='「RAG」を、IT にくわしくない新入社員に、身近なたとえを1つ使って説明したい。最後に、理解を確かめる質問を1つつけて。', mat='', ex='', chk=['term'],
       why='読み手と、たとえ・確かめの質問という形を指定すると、研修でそのまま使える説明になる。', care='たとえは正確さが落ちることがある。大事な所はくわしい説明と合わせる。', cards=['prompt', 'rag']),
  dict(id='t_compare', name='ツールや案を比べて表にする', scene='企画', role='データの分析者', task='比べて', reader='上司・経営層', fmt='tbl', len='m', tone='簡潔に',
       ctx='社内で使う生成 AI のサービスを3つ比べたい。観点は、料金、データが学習に使われるか、管理の機能、日本語の質。わからない所は「要確認」と書いて。', mat='（ここに各社の公式のページの内容を貼る）', ex='', chk=['cite', 'idk', 'num'],
       why='資料を渡して、わからない所は「要確認」にさせると、AI の古い知識で表が埋まるのを防げる。', care='料金と条件はすぐ変わる。公式のページの日付を残す。', cards=['ground', 'factcheck']),
]
TPL_SCENES = ['研修・教育', '会議', '連絡', '開発・導入', '読む', '書く', 'データ', '企画']

# ---------- 画像 ----------
# 各選択肢：[id, 表示, 日本語の言い方, 英語の言い方, タグ（Stable Diffusion 系）]
IMG = [
 dict(k='ar', t='用途と比', one=True, opts=[
   ['a11', 'アイコン（1:1）', '', 'an icon', '', '1:1'], ['a45', 'SNS の投稿（4:5）', '', 'a social media post', '', '4:5'], ['a169', 'スライド・サムネ（16:9）', '', 'a slide or thumbnail', '', '16:9'],
   ['a916', '縦の壁紙・ストーリー（9:16）', '', 'a vertical wallpaper or story', '', '9:16'], ['a32', '写真（3:2）', '', 'a photo print', '', '3:2'], ['a23', 'ポスター（2:3）', '', 'a poster', '', '2:3']]),
 dict(k='style', t='画風', one=True, opts=[
   ['s_photo', '写真のよう', '写真のようにリアルな画像', 'a photorealistic photograph', 'photorealistic, photo'],
   ['s_cine', '映画のワンシーン', '映画のワンシーンのような画像', 'a cinematic film still', 'cinematic still, film grain'],
   ['s_water', '水彩のイラスト', 'やさしい水彩のイラスト', 'a soft watercolor illustration', 'watercolor illustration'],
   ['s_anime', 'アニメ風', 'アニメ風のイラスト', 'an anime-style illustration', 'anime style, cel shading'],
   ['s_3d', '3D の CG', 'やわらかい 3D の CG', 'a soft 3D render', '3d render, soft lighting'],
   ['s_flat', 'フラットなデザイン', 'シンプルなフラットデザインのイラスト', 'a simple flat-design illustration', 'flat design, vector, minimal'],
   ['s_sketch', '鉛筆のスケッチ', '鉛筆のスケッチ', 'a pencil sketch', 'pencil sketch, graphite'],
   ['s_oil', '油絵', '油絵', 'an oil painting', 'oil painting, brush strokes'],
   ['s_pixel', 'ピクセルアート', 'ピクセルアート', 'pixel art', 'pixel art, 16-bit'],
   ['s_icon', '図解・アイコン', '説明用のシンプルな図解', 'a clean explanatory diagram-style illustration', 'infographic, clean icon style']]),
 dict(k='subj', t='主題', one=True, opts=[
   ['u_person', '人物', '', '', ''], ['u_animal', '動物', '動物', 'an animal', 'animal'], ['u_object', '物・商品', '商品', 'a product', 'product shot'],
   ['u_land', '風景', '風景', 'a landscape', 'landscape'], ['u_room', '建物・部屋', '室内', 'an interior space', 'interior'], ['u_food', '料理', '料理', 'a dish of food', 'food photography']]),
 dict(k='what', t='主題をくわしく（自由に）', free='例：白い陶器のマグカップ／柴犬／海辺の灯台'),
 # 人物
 dict(k='age', t='年代', one=True, who=True, opts=[
   ['g20', '20代', '20代の', 'in their twenties', '20s'], ['g30', '30代', '30代の', 'in their thirties', '30s'], ['g40', '40代', '40代の', 'in their forties', '40s'],
   ['g50', '50代', '50代の', 'in their fifties', '50s'], ['g60', '60代以上', '60代以上の', 'in their sixties or older', 'senior']]),
 dict(k='sex', t='性別の表現', one=True, who=True, opts=[
   ['x_f', '女性', '女性', 'woman', 'woman'], ['x_m', '男性', '男性', 'man', 'man'], ['x_n', '決めない', '人', 'person', 'person']]),
 dict(k='num', t='人数', one=True, who=True, opts=[
   ['n1', '1人', '1人の', 'one', 'solo, 1person'], ['n2', '2人', '2人の', 'two', '2people'], ['n3', '少人数（3〜4人）', '3〜4人の', 'a small group of three or four', 'small group']]),
 dict(k='face', t='顔', who=True, opts=[
   ['f_oval', '卵形の輪郭', '卵形の輪郭', 'an oval face', 'oval face'], ['f_round', '丸顔', '丸顔', 'a round face', 'round face'], ['f_long', '面長', '面長の顔', 'a long face', 'long face'],
   ['f_almond', '切れ長の目', '切れ長の目', 'almond-shaped eyes', 'almond eyes'], ['f_bigeye', '丸く大きな目', '丸く大きな目', 'large round eyes', 'large round eyes'],
   ['f_freck', 'そばかす', 'うすいそばかす', 'light freckles', 'freckles'], ['f_beard', '短いひげ', '短く整えたひげ', 'a short neat beard', 'short beard'],
   ['f_glass', '細いフレームのめがね', '細いフレームのめがね', 'thin-framed glasses', 'thin glasses'], ['f_round_g', '丸いめがね', '丸いフレームのめがね', 'round glasses', 'round glasses'],
   ['f_skin', '自然な肌の質感', '自然な肌の質感', 'natural skin texture', 'natural skin texture']]),
 dict(k='hlen', t='髪の長さ', one=True, who=True, opts=[
   ['h_vs', 'ベリーショート', 'ベリーショート', 'very short', 'very short hair'], ['h_s', 'ショート', 'ショート', 'short', 'short hair'],
   ['h_bob', 'ボブ', 'ボブ', 'bob-length', 'bob cut'], ['h_m', 'ミディアム', '肩までの長さ', 'shoulder-length', 'medium hair'], ['h_l', 'ロング', 'ロング', 'long', 'long hair']]),
 dict(k='hstyle', t='髪の形', who=True, opts=[
   ['hs_str', 'ストレート', 'まっすぐ', 'straight', 'straight hair'], ['hs_wave', 'ゆるいウェーブ', 'ゆるいウェーブ', 'softly wavy', 'wavy hair'],
   ['hs_curl', 'くせ毛・パーマ', 'くせ毛', 'curly', 'curly hair'], ['hs_up', 'まとめ髪', '後ろでまとめている', 'tied back', 'hair tied back'],
   ['hs_pony', 'ポニーテール', 'ポニーテール', 'in a ponytail', 'ponytail'], ['hs_bun', 'お団子', 'お団子', 'in a bun', 'hair bun'], ['hs_fade', '刈り上げ', '横を短く刈り上げている', 'with short faded sides', 'fade haircut'],
   ['hs_bang', '前髪あり', '前髪がある', 'with bangs', 'bangs'], ['hs_side', '前髪を横に流す', '前髪を横に流している', 'with side-swept bangs', 'side-swept bangs']]),
 dict(k='hcol', t='髪の色', one=True, who=True, opts=[
   ['hc_bk', '黒', '黒', 'black', 'black hair'], ['hc_dbr', 'こげ茶', 'こげ茶色', 'dark brown', 'dark brown hair'], ['hc_br', '明るい茶', '明るい茶色', 'light brown', 'light brown hair'],
   ['hc_gr', 'グレー', 'グレー', 'gray', 'gray hair'], ['hc_sv', '銀色', '銀色', 'silver', 'silver hair']]),
 dict(k='expr', t='表情', one=True, who=True, opts=[
   ['e_smile', '自然な笑顔', '自然な笑顔', 'a natural smile', 'gentle smile'], ['e_laugh', '大きな笑顔', '歯を見せた明るい笑顔', 'a big bright smile', 'laughing'],
   ['e_calm', 'おだやか', 'おだやかな表情', 'a calm expression', 'calm expression'], ['e_serious', 'まじめ', '真剣な表情', 'a serious expression', 'serious expression'],
   ['e_think', '考えている', '考えこんだ表情', 'a thoughtful expression', 'thoughtful'], ['e_conf', '自信がある', '自信のある表情', 'a confident expression', 'confident'],
   ['e_surp', 'おどろき', 'おどろいた表情', 'a surprised expression', 'surprised']]),
 dict(k='pose', t='ポーズ・動作', one=True, who=True, opts=[
   ['p_stand', '正面に立つ', 'カメラに向かって立っている', 'standing and facing the camera', 'standing, facing viewer'],
   ['p_arms', '腕を組む', '腕を組んで立っている', 'standing with arms crossed', 'arms crossed'],
   ['p_wave', '手を振る', '片手を上げて手を振っている', 'waving one hand', 'waving'],
   ['p_pc', '座って PC 作業', '机でノートパソコンを使っている', 'sitting at a desk working on a laptop', 'sitting, using laptop'],
   ['p_walk', '歩いている', '前を向いて歩いている', 'walking forward', 'walking'],
   ['p_explain', '説明している', 'ホワイトボードの前で説明している', 'explaining in front of a whiteboard', 'presenting, whiteboard'],
   ['p_look', 'ふり返る', '肩ごしにふり返っている', 'looking back over the shoulder', 'looking back'],
   ['p_cup', 'カップを持つ', '両手でカップを持っている', 'holding a cup with both hands', 'holding cup'],
   ['p_talk', '2人で話す', '向かい合って話している', 'talking face to face', 'conversation']]),
 dict(k='wear', t='服装', one=True, who=True, opts=[
   ['w_suit', 'スーツ', '紺色のスーツ', 'a navy suit', 'navy suit'], ['w_bc', 'ビジネスカジュアル', 'ジャケットとシャツのビジネスカジュアル', 'business casual with a blazer', 'business casual, blazer'],
   ['w_work', '作業着', '作業着とヘルメット', 'work clothes and a hard hat', 'workwear, hard hat'], ['w_lab', '白衣', '白衣', 'a white lab coat', 'lab coat'],
   ['w_tee', 'T シャツ', '無地の T シャツ', 'a plain T-shirt', 'plain t-shirt'], ['w_knit', 'ニット', 'やわらかなニットのセーター', 'a soft knit sweater', 'knit sweater'],
   ['w_coat', 'コート', 'ベージュのトレンチコート', 'a beige trench coat', 'trench coat'], ['w_kimono', '着物', '落ち着いた色の着物', 'a kimono in muted colors', 'kimono']]),
 dict(k='item', t='小物', who=True, opts=[
   ['i_pc', 'ノート PC', 'ノートパソコン', 'a laptop', 'laptop'], ['i_tab', 'タブレット', 'タブレット', 'a tablet', 'tablet'], ['i_cup', 'コーヒー', 'コーヒーカップ', 'a coffee cup', 'coffee cup'],
   ['i_book', '本', '本', 'a book', 'book'], ['i_doc', '書類', '書類のファイル', 'a document folder', 'documents']]),
 # 場面
 dict(k='bg', t='背景・場所', one=True, opts=[
   ['b_office', 'オフィス', '明るいオフィス', 'a bright modern office', 'modern office'], ['b_meet', '会議室', 'ガラス張りの会議室', 'a glass-walled meeting room', 'meeting room'],
   ['b_factory', '工場', '清潔な工場の中', 'a clean factory floor', 'factory'], ['b_ware', '倉庫', '棚が並ぶ倉庫', 'a warehouse with tall shelves', 'warehouse'],
   ['b_class', '研修室', '研修室', 'a training room', 'classroom'], ['b_cafe', 'カフェ', '木のぬくもりのあるカフェ', 'a cozy wooden cafe', 'cafe'],
   ['b_city', '街', '都会の通り', 'a city street', 'city street'], ['b_park', '公園', '緑の多い公園', 'a green park', 'park'], ['b_sea', '海辺', '海辺', 'a seaside', 'seaside'],
   ['b_mount', '山', '山の景色', 'a mountain landscape', 'mountains'], ['b_studio', '白いスタジオ', '白いスタジオの背景', 'a plain white studio background', 'white background, studio'],
   ['b_plain', '単色の背景', '淡い単色の背景', 'a soft solid-color background', 'simple background']]),
 dict(k='time', t='時間・天気', one=True, opts=[
   ['t_morn', '朝', '朝', 'in the morning', 'morning'], ['t_noon', '昼', '昼', 'at midday', 'daytime'], ['t_gold', '夕方（ゴールデンアワー）', '夕方のゴールデンアワー', 'during golden hour', 'golden hour'],
   ['t_night', '夜', '夜', 'at night', 'night'], ['t_rain', '雨', '雨の日', 'on a rainy day', 'rain'], ['t_snow', '雪', '雪の日', 'on a snowy day', 'snow'], ['t_cloud', 'くもり', 'くもりの日', 'on an overcast day', 'overcast']]),
 dict(k='light', t='光', one=True, opts=[
   ['l_soft', 'やわらかい自然光', 'やわらかい自然光', 'soft natural light', 'soft natural lighting'], ['l_win', '窓からの光', '窓から入る光', 'light coming through a window', 'window light'],
   ['l_studio', 'スタジオの3点の光', 'スタジオの3点照明', 'three-point studio lighting', 'studio lighting'], ['l_back', '逆光', '逆光で輪郭が光る', 'backlighting with a glowing rim', 'backlit, rim light'],
   ['l_neon', 'ネオン', 'ネオンの光', 'neon lighting', 'neon lights'], ['l_drama', '明暗が強い', '明暗の強いドラマチックな光', 'dramatic high-contrast lighting', 'dramatic lighting']]),
 dict(k='shot', t='構図（写る範囲）', one=True, opts=[
   ['c_close', '顔のアップ', '顔のアップ', 'a close-up of the face', 'close-up'], ['c_bust', '胸から上', '胸から上', 'a chest-up shot', 'upper body'], ['c_waist', '腰から上', '腰から上', 'a waist-up shot', 'cowboy shot'],
   ['c_full', '全身', '全身', 'a full-body shot', 'full body'], ['c_wide', '引き（人は小さく）', '引きで、人は小さく', 'a wide shot with the subject small in frame', 'wide shot']]),
 dict(k='angle', t='カメラの角度', one=True, opts=[
   ['v_eye', '目の高さ', '目の高さから', 'from eye level', 'eye level'], ['v_low', '下から（あおり）', '低い位置から見上げて', 'from a low angle looking up', 'low angle'],
   ['v_high', '上から', '少し上から見下ろして', 'from a slightly high angle', 'high angle'], ['v_top', '真上から', '真上から', 'from directly overhead', 'top-down view'], ['v_side', '横から', '横から', 'from the side', 'side view']]),
 dict(k='lens', t='レンズ', one=True, opts=[
   ['z_24', '広角（24mm）', '24mm の広角レンズで', 'shot on a 24mm wide-angle lens', '24mm, wide angle'], ['z_35', '35mm', '35mm のレンズで', 'shot on a 35mm lens', '35mm'],
   ['z_50', '50mm', '50mm のレンズで', 'shot on a 50mm lens', '50mm'], ['z_85', 'ポートレート（85mm）', '85mm のポートレートレンズで', 'shot on an 85mm portrait lens', '85mm, portrait'],
   ['z_200', '望遠（200mm）', '200mm の望遠レンズで', 'shot on a 200mm telephoto lens', 'telephoto'], ['z_macro', 'マクロ', 'マクロレンズで細部まで', 'shot with a macro lens', 'macro']]),
 dict(k='dof', t='ピント', one=True, opts=[
   ['d_bokeh', '背景をぼかす', '背景はやわらかくぼかして', 'with a softly blurred background', 'bokeh, shallow depth of field'], ['d_deep', '全体にピント', '全体にピントを合わせて', 'with everything in sharp focus', 'deep focus']]),
 dict(k='tone', t='色調', one=True, opts=[
   ['o_nat', '自然な色', '自然な色合い', 'natural colors', 'natural colors'], ['o_warm', 'あたたかい', 'あたたかみのある色', 'warm tones', 'warm tones'], ['o_cool', 'すずしい', 'すずしげな青みの色', 'cool bluish tones', 'cool tones'],
   ['o_pastel', 'パステル', 'やさしいパステルカラー', 'soft pastel colors', 'pastel colors'], ['o_mono', 'モノクロ', 'モノクロ', 'black and white', 'monochrome'], ['o_vivid', '鮮やか', '鮮やかな色', 'vivid saturated colors', 'vivid colors']]),
 dict(k='mood', t='雰囲気', opts=[
   ['m_bright', '明るい', '明るい', 'bright', 'cheerful'], ['m_calm', '落ち着いた', '落ち着いた', 'calm', 'calm'], ['m_pro', 'プロらしい', '信頼感のある', 'professional and trustworthy', 'professional'],
   ['m_fun', '楽しい', '楽しげな', 'playful', 'playful'], ['m_future', '未来的', '未来的な', 'futuristic', 'futuristic'], ['m_retro', 'なつかしい', 'なつかしい', 'nostalgic', 'nostalgic']]),
 dict(k='text', t='画像に入れる文字（入れないなら空のまま）', free='例：新入社員研修 2027'),
 dict(k='font', t='文字の書体', one=True, opts=[
   ['ft_goth', 'ゴシック体', '太いゴシック体', 'a bold sans-serif typeface', 'bold sans-serif text'], ['ft_min', '明朝体', '上品な明朝体', 'an elegant serif typeface', 'serif text'], ['ft_hand', '手書き風', '手書き風の文字', 'a hand-lettered style', 'hand-lettering']]),
 dict(k='avoid', t='入れたくないもの', opts=[
   ['v_text', '文字・ロゴ', '文字やロゴのない、すっきりした画面にする', 'no text or logos', 'text, logo, watermark'], ['v_hand', '不自然な手', '手は自然な5本の指にする', 'natural hands with five fingers', 'extra fingers, deformed hands'],
   ['v_extra', '人の数が増える', '人数は指定どおりにする', 'exactly the requested number of people', 'extra people, duplicate'], ['v_blur', 'ぼやけ', 'くっきりと鮮明に仕上げる', 'sharp and crisp', 'blurry, low quality'],
   ['v_dist', '顔のゆがみ', '顔立ちは自然で整った形にする', 'natural, well-proportioned facial features', 'distorted face']]),
 dict(k='extra', t='付け足し（自由に）', free='例：窓の外に桜が見える'),
]
IMG_MODES = [('gem', 'Gemini（自然な文・日本語）'), ('gemen', 'Gemini・ChatGPT（英語）'), ('head', '見出しつき（どの AI でも）'), ('sd', 'Stable Diffusion 系（タグ）'), ('mj', 'Midjourney')]

# ---------- 第2段（2026-12-30） ----------
TASKS += [('役になりきって練習の相手をして', 'ロールプレイ'), ('決まった形に抜き出して', '抜き出す'), ('調べる計画を立てて', '計画'), ('このプロンプトをより良くして', '改善')]
TPL += [
  dict(id='t_role', name='研修のロールプレイの相手', scene='研修・教育', role='お客さま役（少しきびしい）', task='役になりきって練習の相手をして', reader='新入社員', fmt='par', len='s', tone='ていねい',
       ctx='新入社員が、納期の遅れをお客さまに電話でおわびする練習をしたい。あなたはお客さま役。1回に1〜2文で返し、こちらの返事を待って。10往復したら、良かった点と直す点を3つずつ教えて。', mat='', ex='', chk=['ask'],
       why='役・場面・1回の長さ・終わり方を決めると、練習の相手として使える。最後にふり返りを頼むのがコツ。声で話せる AI（Gemini Live など）でも使える。', care='実在の会社名・人名は使わない。評価は目安で、最後は講師が見る。', cards=['sysprompt', 'voice']),
  dict(id='t_extract', name='文章から表に抜き出す', scene='データ', role='データの分析者', task='決まった形に抜き出して', reader='同じ部署の人', fmt='tbl', len='m', tone='簡潔に',
       ctx='研修のアンケートの自由記述から、「良かった点」「困った点」「要望」の3列の表にしたい。1つの回答に複数あれば分けて、どれにも当たらないものは「その他」に。', mat='（ここにアンケートの自由記述を貼る。名前は消す）', ex='良かった点：演習が多い｜困った点：画面が小さい｜要望：資料を前もってほしい', chk=['num', 'anon', 'idk'],
       why='列と、当てはまらないときの扱いを先に決めると、表がそろう。例を1行見せると形がぶれない。', care='件数は元の回答と照らす。個人がわかる内容は消す。', cards=['struct', 'fewshot']),
  dict(id='t_research', name='調べものを頼む（Deep Research 向け）', scene='読む', role='データの分析者', task='調べる計画を立てて', reader='上司・経営層', fmt='head', len='l', tone='簡潔に',
       ctx='2027年に、社内で AI エージェントを試すときに確かめるべき国内のルールとガイドラインを調べたい。官公庁と公的な団体の資料を優先し、それぞれ公表日と URL を残して。最後に、まだ決まっていないことを分けて書いて。', mat='', ex='', chk=['cite', 'guess', 'idk'],
       why='目的・出典の優先順・日付と URL・決まっていないことの扱いを書くと、確かめやすいレポートになる。', care='出典は自分で開いて読む。法的な判断は担当の部署に。', cards=['deepres', 'factcheck']),
  dict(id='t_improve', name='自分のプロンプトを直してもらう', scene='書く', role='編集者', task='このプロンプトをより良くして', reader='同じ部署の人', fmt='head', len='m', tone='簡潔に',
       ctx='下の「資料」のプロンプトを、ねらいどおりの答えが出やすいように直して。足りない情報があれば、直す前に質問して。直した理由も短く書いて。', mat='（ここに直したいプロンプトを貼る）', ex='', chk=['ask'],
       why='直した理由を書かせると、次から自分で書けるようになる。', care='直したプロンプトは、同じ例で前と比べて確かめる。', cards=['metap', 'eval']),
  dict(id='t_check', name='AI の答えを点検させる（見直し役）', scene='読む', role='校閲者', task='抜けと矛盾を指摘して', reader='専門家', fmt='tbl', len='m', tone='簡潔に',
       ctx='別の AI が書いた答えを、元の資料と照らして点検して。表の列は「場所」「問題」「元の資料ではどうか」「直し方」。', mat='（ここに AI の答えと、元の資料を「答え」「資料」に分けて貼る）', ex='', chk=['cite', 'num', 'idk'],
       why='作る役と見直す役を分けると、まちがいに気づきやすい（自己修正の連鎖）。', care='点検役もまちがえる。最後は人が元の資料で確かめる。', cards=['chain', 'factcheck']),
]
# 画像：おまかせセット（1回のタップでまとめて入る）
IMG_PRESETS = [
  dict(id='pr_kenshu', name='研修スライドの人物', s=dict(ar='a169', style='s_photo', subj='u_person', age='g30', sex='x_f', num='n1', hlen='h_m', hstyle=['hs_str'], hcol='hc_dbr', expr='e_smile', pose='p_explain', wear='w_bc', bg='b_class', time='t_morn', light='l_win', shot='c_waist', angle='v_eye', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_pro'], avoid=['v_text', 'v_hand'])),
  dict(id='pr_icon', name='SNS のアイコン', s=dict(ar='a11', style='s_anime', subj='u_person', age='g20', sex='x_n', num='n1', hlen='h_bob', hstyle=['hs_bang'], hcol='hc_br', expr='e_smile', wear='w_knit', bg='b_plain', light='l_soft', shot='c_bust', angle='v_eye', tone='o_pastel', mood=['m_bright'], avoid=['v_text'])),
  dict(id='pr_team', name='社内報の2人', s=dict(ar='a32', style='s_photo', subj='u_person', age='g40', sex='x_m', num='n2', hlen='h_s', hcol='hc_bk', expr='e_smile', pose='p_talk', wear='w_suit', bg='b_meet', time='t_noon', light='l_soft', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_nat', mood=['m_pro', 'm_bright'], avoid=['v_text', 'v_extra'])),
  dict(id='pr_site', name='工場の現場', s=dict(ar='a169', style='s_photo', subj='u_person', age='g50', sex='x_m', num='n1', hlen='h_vs', hcol='hc_gr', expr='e_conf', pose='p_arms', wear='w_work', bg='b_factory', time='t_noon', light='l_soft', shot='c_waist', angle='v_low', lens='z_35', dof='d_bokeh', tone='o_cool', mood=['m_pro'])),
  dict(id='pr_product', name='商品の写真', s=dict(ar='a45', style='s_photo', subj='u_object', bg='b_studio', light='l_studio', angle='v_high', lens='z_85', dof='d_bokeh', tone='o_nat', avoid=['v_text']), f=dict(what='白い陶器のマグカップ')),
  dict(id='pr_poster', name='季節のポスター', s=dict(ar='a23', style='s_water', subj='u_land', bg='b_mount', time='t_morn', light='l_soft', tone='o_pastel', mood=['m_calm'], font='ft_min'), f=dict(what='桜の咲く山あいの村', text='春の研修 2027')),
  dict(id='pr_night', name='夜の街（映画風）', s=dict(ar='a169', style='s_cine', subj='u_person', age='g30', sex='x_m', num='n1', hlen='h_s', hcol='hc_bk', expr='e_think', pose='p_walk', wear='w_coat', bg='b_city', time='t_night', light='l_neon', shot='c_full', angle='v_low', lens='z_35', dof='d_bokeh', tone='o_cool', mood=['m_future'])),
  dict(id='pr_food', name='料理（真上から）', s=dict(ar='a11', style='s_photo', subj='u_food', bg='b_cafe', time='t_morn', light='l_win', angle='v_top', lens='z_50', dof='d_deep', tone='o_warm', mood=['m_calm']), f=dict(what='焼き魚とごはんとみそ汁の朝ごはん')),
]

# 画像：細かい項目（文字だけで選ぶ。txt=True）。各選択肢：[id, 表示, 日本語の言い方, 英語の言い方, タグ]
IMG += [
  dict(k='shoot', t='撮影の種類', one=True, txt=True, opts=[
    ['sp_id', '証明写真・プロフィール', 'プロフィール用の写真のように、背景はすっきりと', 'as a clean profile photo with a simple background', 'profile photo, simple background'],
    ['sp_snap', '自然なスナップ', '自然な瞬間をとらえたスナップ写真のように', 'as a candid snapshot capturing a natural moment', 'candid snapshot'],
    ['sp_studio', 'スタジオ撮影', 'スタジオで照明を整えて撮ったように', 'as a studio shoot with controlled lighting', 'studio photography'],
    ['sp_edit', '雑誌のような写真', '雑誌の写真のように、構図と色を整えて', 'as an editorial magazine photo with refined composition and color', 'editorial photography'],
    ['sp_prod', '商品写真', '商品写真のように、形と質感がよく分かるように', 'as a product photo that clearly shows the shape and texture', 'product photography'],
    ['sp_food', '料理写真', '料理写真のように、湯気やつやが分かるように', 'as a food photo that shows steam and glossy texture', 'food photography'],
    ['sp_arch', '建物・室内の写真', '建物や室内の写真のように、たての線をまっすぐに保って', 'as an architectural photo with straight vertical lines', 'architectural photography'],
    ['sp_doc', '資料・図鑑用', '資料や図鑑に使えるように、全体と特徴がはっきり分かるように', 'as a reference image for a guidebook, showing the whole subject and its features clearly', 'reference photo, clear details'],
  ]),
  dict(k='eye', t='目の形', one=True, who=True, txt=True, opts=[
    ['ey_almond', '切れ長', '切れ長の目', 'almond-shaped, narrow eyes', 'narrow eyes'],
    ['ey_round', '丸い目', '丸い目', 'round eyes', 'round eyes'],
    ['ey_down', 'たれ目', '目じりが少し下がった目', 'gently downturned eyes', 'droopy eyes'],
    ['ey_up', 'つり目', '目じりが少し上がった目', 'slightly upturned eyes', 'upturned eyes'],
    ['ey_hood', '奥二重', '奥二重の目', 'hooded eyes with a subtle crease', 'hooded eyes'],
    ['ey_dbl', 'くっきりした二重', 'くっきりした二重の目', 'eyes with a clear double-eyelid crease', 'double eyelids'],
  ]),
  dict(k='brow', t='眉', one=True, who=True, txt=True, opts=[
    ['br_nat', '自然な眉', '自然な形の眉', 'natural eyebrows', 'natural eyebrows'],
    ['br_str', '太めでまっすぐ', '太めでまっすぐな眉', 'thick, straight eyebrows', 'thick straight eyebrows'],
    ['br_thin', '細め', '細めの眉', 'thin eyebrows', 'thin eyebrows'],
    ['br_arch', 'ゆるいアーチ', 'ゆるいアーチの眉', 'softly arched eyebrows', 'arched eyebrows'],
    ['br_bold', '濃い眉', '濃い眉', 'bold, dark eyebrows', 'bold eyebrows'],
  ]),
  dict(k='eyecol', t='瞳の色', one=True, who=True, txt=True, opts=[
    ['ec_bk', '黒', '黒い瞳', 'black eyes', 'black eyes'],
    ['ec_dbr', 'こげ茶', 'こげ茶の瞳', 'dark brown eyes', 'dark brown eyes'],
    ['ec_lbr', '明るい茶', '明るい茶色の瞳', 'light brown eyes', 'light brown eyes'],
    ['ec_hz', 'ヘーゼル', 'ヘーゼルの瞳', 'hazel eyes', 'hazel eyes'],
    ['ec_bl', '青', '青い瞳', 'blue eyes', 'blue eyes'],
    ['ec_gr', '緑', '緑の瞳', 'green eyes', 'green eyes'],
    ['ec_gy', '灰色', '灰色の瞳', 'gray eyes', 'gray eyes'],
  ]),
  dict(k='bang', t='前髪', one=True, who=True, txt=True, opts=[
    ['bg_none', '前髪なし', '前髪を上げておでこを出す', 'no bangs, forehead visible', 'no bangs, forehead'],
    ['bg_short', '短い前髪', '眉より上の短い前髪', 'short bangs above the eyebrows', 'short bangs'],
    ['bg_full', 'そろえた前髪', 'まっすぐ切りそろえた前髪', 'straight-cut full bangs', 'blunt bangs'],
    ['bg_side', '流した前髪', '横に流した前髪', 'side-swept bangs', 'side-swept bangs'],
    ['bg_cen', '真ん中で分ける', '真ん中で分けた前髪', 'center-parted bangs', 'center part'],
    ['bg_back', 'かきあげる', '後ろにかきあげた前髪', 'hair swept back from the face', 'swept back hair'],
  ]),
  dict(k='makeup', t='メイク', who=True, txt=True, opts=[
    ['mk_none', 'メイクなし', 'メイクはしていない', 'no makeup', 'no makeup'],
    ['mk_nat', 'ナチュラル', 'ナチュラルなメイク', 'natural makeup', 'natural makeup'],
    ['mk_light', 'うすいメイク', 'すっぴんに近いうすいメイク', 'very light, barely-there makeup', 'light makeup'],
    ['mk_biz', 'きちんとしたメイク', '仕事向けのきちんとしたメイク', 'polished, professional makeup', 'professional makeup'],
    ['mk_cheek', '血色のある頬', '血色のある頬', 'a healthy flush on the cheeks', 'blush'],
    ['mk_nude', '落ち着いた色の口紅', '落ち着いた色の口紅', 'muted, neutral lipstick', 'nude lipstick'],
    ['mk_red', '赤い口紅', '赤い口紅', 'red lipstick', 'red lipstick'],
    ['mk_line', 'はっきりしたアイライン', 'はっきりしたアイライン', 'defined eyeliner', 'eyeliner'],
    ['mk_shine', 'きらめくアイシャドウ', '細かくきらめくアイシャドウ', 'subtle shimmer eyeshadow', 'shimmer eyeshadow'],
  ]),
  dict(k='skin', t='肌の質感', who=True, txt=True, opts=[
    ['sk_pore', '毛穴まで自然', '毛穴まで見える自然な肌', 'natural skin with visible pores', 'skin pores, natural skin'],
    ['sk_glow', 'つや', 'つやのある肌', 'skin with a healthy glow', 'glowing skin'],
    ['sk_matte', 'さらっとしたマット', 'さらっとしたマットな肌', 'smooth matte skin', 'matte skin'],
    ['sk_tan', '日焼け', '日に焼けた肌', 'sun-tanned skin', 'tanned skin'],
    ['sk_age', '年齢に合ったしわ', '年齢に合った自然なしわ', 'natural, age-appropriate fine lines', 'natural wrinkles'],
    ['sk_real', '修正しすぎない', '修正しすぎない、写真らしい肌', 'skin that is not over-retouched, true to a real photo', 'no airbrushing, realistic skin'],
  ]),
  dict(k='inten', t='表情・ポーズの強さ', one=True, who=True, txt=True, opts=[
    ['in_low', '控えめ', '表情もポーズも控えめで自然に', 'keep the expression and pose subtle and natural', 'subtle expression'],
    ['in_mid', 'ふつう', '', '', ''],
    ['in_high', '大きめ', '表情もポーズも大きく、生き生きと', 'make the expression and pose big and lively', 'expressive, dynamic pose'],
  ]),
  dict(k='wcol', t='服の色', who=True, txt=True, opts=[
    ['wc_wh', '白', '白', 'white', 'white clothes'],
    ['wc_bk', '黒', '黒', 'black', 'black clothes'],
    ['wc_nv', '紺', '紺', 'navy', 'navy clothes'],
    ['wc_gy', 'グレー', 'グレー', 'gray', 'gray clothes'],
    ['wc_bg', 'ベージュ', 'ベージュ', 'beige', 'beige clothes'],
    ['wc_br', '茶', '茶色', 'brown', 'brown clothes'],
    ['wc_gr', '緑', '緑', 'green', 'green clothes'],
    ['wc_bl', '青', '青', 'blue', 'blue clothes'],
    ['wc_rd', '赤', '赤', 'red', 'red clothes'],
    ['wc_mute', 'くすんだ色', 'くすんだやさしい色', 'muted soft tones', 'muted colors'],
  ]),
  dict(k='wpat', t='服の柄', one=True, who=True, txt=True, opts=[
    ['wp_solid', '無地', '無地', 'solid, no pattern', 'plain'],
    ['wp_stripe', 'ストライプ', 'ストライプ', 'striped', 'striped'],
    ['wp_check', 'チェック', 'チェック', 'checked', 'plaid'],
    ['wp_hound', '千鳥格子', '千鳥格子', 'houndstooth', 'houndstooth'],
    ['wp_flower', '花柄', '花柄', 'floral', 'floral pattern'],
    ['wp_dot', '水玉', '水玉', 'polka-dot', 'polka dots'],
  ]),
  dict(k='acc', t='身につけるもの', who=True, txt=True, opts=[
    ['ac_sun', 'サングラス', 'サングラス', 'sunglasses', 'sunglasses'],
    ['ac_watch', '腕時計', '腕時計', 'a wristwatch', 'wristwatch'],
    ['ac_ear', '小さなピアス', '小さなピアス', 'small earrings', 'small earrings'],
    ['ac_neck', 'シンプルなネックレス', 'シンプルなネックレス', 'a simple necklace', 'simple necklace'],
    ['ac_hat', '帽子', '帽子', 'a hat', 'hat'],
    ['ac_scarf', 'マフラー・スカーフ', 'マフラー', 'a scarf', 'scarf'],
    ['ac_badge', '名札', '首から下げた名札', 'an ID badge on a lanyard', 'id badge, lanyard'],
    ['ac_head', 'ヘッドセット', 'ヘッドセット', 'a headset', 'headset'],
  ]),
  dict(k='season', t='季節', one=True, txt=True, opts=[
    ['se_spr', '春', '春、桜が咲くころ', 'in spring, with cherry blossoms', 'spring, cherry blossoms'],
    ['se_esu', '初夏', '初夏、新緑のころ', 'in early summer, with fresh green leaves', 'early summer, fresh greenery'],
    ['se_sum', '夏', '夏の強い日ざしのなか', 'in summer, under strong sunlight', 'summer, strong sunlight'],
    ['se_rain', '梅雨', '梅雨のしっとりした空気のなか', 'in the rainy season, with damp air', 'rainy season, damp atmosphere'],
    ['se_aut', '秋', '秋、紅葉のころ', 'in autumn, with red and yellow leaves', 'autumn leaves'],
    ['se_win', '冬', '冬の冷たい空気のなか', 'in winter, with crisp cold air', 'winter, cold air'],
  ]),
  dict(k='ldir', t='光の向きと質（自由に）', free='例：左前からのやわらかい光、上からの強い光'),
  dict(k='pos', t='画面のどこに置くか', one=True, txt=True, opts=[
    ['ps_c', '中央', '主題を画面の中央に置く', 'the subject centered in the frame', 'centered composition'],
    ['ps_l', '左寄り（三分割）', '主題を画面の左3分の1に置く', 'the subject placed on the left third of the frame', 'rule of thirds, subject on the left'],
    ['ps_r', '右寄り（三分割）', '主題を画面の右3分の1に置く', 'the subject placed on the right third of the frame', 'rule of thirds, subject on the right'],
    ['ps_top', '上に余白', '上に文字を入れる余白を空ける', 'empty space at the top for text', 'copy space at top'],
    ['ps_side', '横に余白', '横に文字を入れる余白を空ける', 'empty space on one side for text', 'copy space on the side'],
    ['ps_sym', '左右対称', '左右対称の構図にする', 'a symmetrical composition', 'symmetrical composition'],
  ]),
  dict(k='mat', t='素材・質感', txt=True, opts=[
    ['mt_wood', '木', '木の質感', 'wood texture', 'wood texture'],
    ['mt_metal', '金属', '金属の質感', 'metal texture', 'metallic texture'],
    ['mt_glass', 'ガラス', 'ガラスの透明感', 'clear glass', 'glass'],
    ['mt_cer', '陶器', '陶器の質感', 'ceramic texture', 'ceramic'],
    ['mt_linen', '布（リネン）', 'リネンの布の質感', 'linen fabric texture', 'linen fabric'],
    ['mt_knit', 'ニット', 'ニットの編み目', 'knit texture', 'knit texture'],
    ['mt_leather', '革', '革の質感', 'leather texture', 'leather'],
    ['mt_paper', '紙', '紙の質感', 'paper texture', 'paper texture'],
    ['mt_stone', '石', '石の質感', 'stone texture', 'stone texture'],
  ]),
  dict(k='sheet', t='設定画（同じ人物・物をそろえる）', one=True, txt=True, opts=[
    ['sh_turn', '向きの設定画', '同じ人物（物）を、正面・横・後ろから見た3つの姿で、1枚に並べた設定画にする', 'a turnaround reference sheet showing the same subject from the front, side and back, side by side on one image', 'turnaround sheet, front view, side view, back view'],
    ['sh_expr', '表情の設定画', '同じ人物の4つの表情（笑顔・まじめ・おどろき・考えている）を、1枚に並べた設定画にする', 'an expression sheet showing the same person with four expressions (smiling, serious, surprised, thinking) on one image', 'expression sheet, multiple expressions'],
  ]),
]
# 画像：手順（どの段にどの項目を出すか）
IMG_STEPS = [
  ('use', '用途と画風', ['ar', 'style', 'shoot', 'subj', 'what']),
  ('who', '人物', ['num', 'sex', 'age', 'face', 'eye', 'brow', 'eyecol']),
  ('hair', '髪', ['hlen', 'hstyle', 'bang', 'hcol']),
  ('look', 'メイク・肌', ['makeup', 'skin']),
  ('act', '表情・ポーズ・服', ['expr', 'inten', 'pose', 'wear', 'wcol', 'wpat', 'acc', 'item']),
  ('place', '場所と光', ['bg', 'season', 'time', 'light', 'ldir']),
  ('cam', 'カメラ', ['shot', 'pos', 'angle', 'lens', 'dof']),
  ('fin', '仕上げ', ['tone', 'mood', 'mat', 'sheet', 'text', 'font', 'avoid', 'extra']),
]
# ---------- 動画 ----------
# 各選択肢：[id, 表示, 日本語の言い方, 英語の言い方]
VID = [
 dict(k='vstyle', t='画風', one=True, opts=[
   ['vs_real', '実写のよう', '実写のような映像', 'A photorealistic live-action video'], ['vs_cine', '映画のよう', '映画のワンシーンのような映像', 'A cinematic film-like video'],
   ['vs_anime', 'アニメ', 'アニメ風の映像', 'An anime-style animation'], ['vs_3d', '3D アニメ', 'やわらかい 3D アニメーション', 'A soft 3D animation'],
   ['vs_clay', 'ねんどのコマ撮り', 'ねんどのコマ撮り風の映像', 'A claymation stop-motion video'], ['vs_water', '水彩が動く', '水彩画が動くような映像', 'An animated watercolor painting']]),
 dict(k='vsubj', t='主題（だれ・何が）', free='例：30代の女性の講師／白い子犬／赤い路面電車'),
 dict(k='vact', t='動き（何をする）', free='例：ホワイトボードの前で、笑顔で説明を始める'),
 dict(k='vshot', t='ショット（写る範囲）', one=True, opts=[
   ['vh_cu', '顔のアップ', '顔のアップで', 'a close-up shot'], ['vh_med', '腰から上', '腰から上のミディアムショットで', 'a medium shot'],
   ['vh_full', '全身', '全身が入るように', 'a full shot'], ['vh_wide', '引き（場所がわかる）', '場所全体がわかる引きの画で', 'a wide establishing shot'],
   ['vh_ots', '肩ごし', '肩ごしのショットで', 'an over-the-shoulder shot'], ['vh_pov', '主観（人物の目線）', '人物の目線（主観）で', 'a point-of-view shot']]),
 dict(k='vangle', t='カメラの角度', one=True, opts=[
   ['va_eye', '目の高さ', '目の高さから', 'at eye level'], ['va_low', '下から', '低い位置から見上げて', 'from a low angle'],
   ['va_high', '上から', '高い位置から見下ろして', 'from a high angle'], ['va_top', '真上から', '真上から', "from a top-down bird's-eye view"],
   ['va_dutch', 'ななめに傾ける', 'カメラをななめに傾けて', 'with a Dutch (canted) angle']]),
 dict(k='vmove', t='カメラの動き', one=True, opts=[
   ['vm_static', '固定', 'カメラは固定。', 'The camera is static.'], ['vm_pan', 'パン（左右に首をふる）', 'カメラはゆっくり左から右へパンする。', 'The camera slowly pans from left to right.'],
   ['vm_tilt', 'ティルト（上下に首をふる）', 'カメラは下から上へ、ゆっくりティルトする。', 'The camera slowly tilts up.'], ['vm_dolly', 'ドリー（近づく）', 'カメラはゆっくり人物に近づく（ドリーイン）。', 'The camera slowly dollies in toward the subject.'],
   ['vm_truck', 'トラック（横に動く）', 'カメラは人物と平行に、横へ動く（トラック）。', 'The camera trucks sideways alongside the subject.'], ['vm_zoom', 'ズーム', 'ゆっくりズームインする。', 'The camera slowly zooms in.'],
   ['vm_crane', 'クレーン（上がる）', 'カメラはクレーンで高く上がっていく。', 'The camera rises up on a crane.'], ['vm_drone', 'ドローン（空から）', 'ドローンで空から場所に近づく。', 'An aerial drone shot flies toward the scene.'],
   ['vm_hand', '手持ち', '手持ちのカメラで、少しゆれる。', 'Handheld camera with a slight natural shake.'], ['vm_arc', '回りこむ（アーク）', 'カメラは人物のまわりを、半周回りこむ。', 'The camera arcs halfway around the subject.']]),
 dict(k='vlens', t='レンズとピント', one=True, opts=[
   ['vl_wide', '広角', '広角レンズで', 'with a wide-angle lens'], ['vl_tele', '望遠', '望遠レンズで', 'with a telephoto lens'],
   ['vl_bokeh', '背景をぼかす', '背景をやわらかくぼかして', 'with a shallow depth of field'], ['vl_rack', 'ピントを送る', '手前から奥へピントを送って', 'with a rack focus from the foreground to the background']]),
 dict(k='vlight', t='光と雰囲気', one=True, opts=[
   ['vg_soft', 'やわらかい光', 'やわらかい自然光', 'soft natural light'], ['vg_gold', '夕方の光', '夕方のあたたかい光', 'warm golden-hour light'],
   ['vg_night', '夜のネオン', '夜のネオンの光', 'neon light at night'], ['vg_drama', '明暗が強い', '明暗の強いドラマチックな光', 'dramatic high-contrast lighting'],
   ['vg_bright', '明るく元気', '明るく元気な雰囲気', 'a bright, upbeat mood'], ['vg_calm', '静か', '静かで落ち着いた雰囲気', 'a calm, quiet mood']]),
 dict(k='vpace', t='時間の流れ', one=True, opts=[
   ['vp_slow', 'ゆっくり', 'ゆったりしたペースで', 'at a slow, gentle pace'], ['vp_norm', 'ふつう', 'ふつうの速さで', 'at a natural pace'],
   ['vp_fast', 'テンポよく', 'テンポよく', 'at a brisk, energetic pace'], ['vp_slowmo', 'スローモーション', 'スローモーションで', 'in slow motion'], ['vp_lapse', 'タイムラプス', 'タイムラプス（早回し）で', 'as a time-lapse']]),
 dict(k='vaudio', t='音', opts=[
   ['vo_line', 'セリフ', 'セリフ', 'dialogue'], ['vo_sfx', '効果音', '効果音', 'sound effects'], ['vo_amb', 'まわりの音', 'まわりの環境音', 'ambient sound'],
   ['vo_music', '音楽', '背景の音楽', 'background music'], ['vo_none', '音なし', '音なし', 'no audio']]),
 dict(k='vline', t='セリフ（入れるなら）', free='例：ようこそ、2027年の研修へ。'),
 dict(k='vratio', t='向き', one=True, opts=[['vr_169', '横（16:9）', '横長の16:9', '16:9 landscape'], ['vr_916', '縦（9:16）', '縦長の9:16', '9:16 vertical']]),
 dict(k='vavoid', t='入れたくないもの', opts=[
   ['vx_text', '文字・字幕', '画面に文字や字幕は入れない', 'no on-screen text or subtitles'], ['vx_logo', 'ロゴ', 'ロゴは入れない', 'no logos'], ['vx_blur', 'ぼやけ', 'くっきりと鮮明に', 'sharp and clear, no blur']]),
]
VID_STEPS = [
  ('what', '何を', ['vstyle', 'vsubj', 'vact', 'bg', 'time']),
  ('cam', 'カメラ', ['vshot', 'vangle', 'vmove', 'vlens']),
  ('feel', '光と時間', ['vlight', 'vpace']),
  ('snd', '音と仕上げ', ['vaudio', 'vline', 'vratio', 'vavoid']),
]
VID_MODES = [('gem', 'Gemini（日本語）'), ('en', '英語（どの AI でも）'), ('head', '見出しつき')]
