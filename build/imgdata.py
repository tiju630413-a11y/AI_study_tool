# 画像・動画のプロンプトの項目（2026-12-30 作り直し。絵は使わず、文字だけで選ぶ）
# 各選択肢：[id, 表示, 日本語の言い方, 英語の言い方, タグ（Stable Diffusion 系）]
#   タグに「||」があると、その後ろは Negative prompt に入る。
# 項目（グループ）のキー：
#   k 名前 / t 見出し / one 1つだけ選ぶ / opts 選択肢 / free 自由に書く欄（例）
#   on 出す「何を作る」の種類 / when ほかの項目の値で出す / sec 出力のまとまり
#   own 1つの文にする（jp 日本語の頭・jj つなぎ・ep 英語の見出し）
#   kp 添付画像をもとに作るとき「変えないもの」に当たるキー / fo 女性だけ・mo 男性だけの選択肢
#   rnd False ならおまかせで選ばない / note 見出しの下の説明 / subj 主題の文に使う

P = ['kf', 'km', 'kp']           # 人物
ALL_BG = P + ['ka', 'kv', 'kpl', 'kcr', 'kfood']

IMG_KINDS = dict(k='kind', t='何を作る', one=True, rnd=False, subj=True, opts=[
  ['kf', '女性', '女性', 'woman', 'woman'],
  ['km', '男性', '男性', 'man', 'man'],
  ['kp', '人物（性別を決めない・何人か）', '人物', 'person', 'person'],
  ['ka', '動物', '動物', 'animal', 'animal'],
  ['kv', '乗り物', '乗り物', 'vehicle', 'vehicle'],
  ['kfood', '料理・飲み物', '料理', 'food', 'food photography'],
  ['kobj', '物・商品', '商品', 'product', 'product shot'],
  ['kpl', '植物・花', '植物', 'plant', 'plant'],
  ['kland', '風景・自然', '風景', 'landscape', 'landscape'],
  ['karch', '建物・室内・街', '建物', 'architecture', 'architecture'],
  ['kcr', '空想の生き物・ロボット', '空想の生き物', 'fantasy creature', 'fantasy creature'],
  ['kdiag', '図解・アイコン', '図解', 'diagram', 'infographic'],
])

IMG = [IMG_KINDS,
 # ---------------- 1 用途と画風 ----------------
 dict(k='ar', t='用途と比', one=True, sec='-', opts=[
   ['a11', 'アイコン（1:1）', '', 'an icon', '', '1:1'], ['a45', 'SNS の投稿（4:5）', '', 'a social media post', '', '4:5'],
   ['a34', '縦の写真（3:4）', '', 'a vertical photo', '', '3:4'], ['a43', '横の写真（4:3）', '', 'a horizontal photo', '', '4:3'],
   ['a169', 'スライド・サムネ（16:9）', '', 'a slide or thumbnail', '', '16:9'], ['a916', '縦の壁紙・ストーリー（9:16）', '', 'a vertical wallpaper or story', '', '9:16'],
   ['a32', '写真のプリント（3:2）', '', 'a photo print', '', '3:2'], ['a23', 'ポスター（2:3）', '', 'a poster', '', '2:3'], ['a219', '映画のような横長（21:9）', '', 'a cinematic widescreen frame', '', '21:9']]),
 dict(k='res', t='解像度', one=True, rnd=False, sec='-', note='選べる解像度は道具によってちがいます（Gemini は 1K・2K・4K、Midjourney は HD）。アプリや API の設定で選べるときは、そちらで決めます。', opts=[
   ['r1', '標準（1K）', '', '', ''], ['r2', '高い（2K）', '解像度は 2K で', 'Render at 2K resolution', ''], ['r4', 'とても高い（4K）', '解像度は 4K で', 'Render at 4K resolution', '']]),
 dict(k='style', t='画風', one=True, sec='-', kp='style', opts=[
   ['s_photo', '写真のよう', '写真のようにリアルな画像', 'a photorealistic photograph', 'photorealistic, photo'],
   ['s_cine', '映画のワンシーン', '映画のワンシーンのような画像', 'a cinematic film still', 'cinematic still'],
   ['s_doc', 'ドキュメンタリー写真', '報道やドキュメンタリーのような、ありのままの写真', 'an unstaged documentary photograph', 'documentary photography, candid'],
   ['s_film', 'フィルム写真', 'フィルムカメラで撮った写真', 'a photograph shot on analog film', 'analog film photo, film grain'],
   ['s_polar', 'インスタント写真', 'インスタントカメラで撮った写真', 'an instant-camera photo', 'instant photo, polaroid style'],
   ['s_water', '水彩', 'やさしい水彩のイラスト', 'a soft watercolor illustration', 'watercolor illustration'],
   ['s_oil', '油絵', '油絵', 'an oil painting', 'oil painting, brush strokes'],
   ['s_pencil', '鉛筆のスケッチ', '鉛筆のスケッチ', 'a pencil sketch', 'pencil sketch, graphite'],
   ['s_cpen', '色鉛筆', '色鉛筆の絵', 'a colored-pencil drawing', 'colored pencil drawing'],
   ['s_pastel', 'パステル画', 'パステル画', 'a soft pastel drawing', 'pastel drawing'],
   ['s_ink', '墨絵（水墨画）', '墨のにじみをいかした水墨画', 'a Japanese ink-wash painting', 'ink wash painting, sumi-e'],
   ['s_ukiyo', '木版画（浮世絵風）', '江戸時代の木版画（浮世絵）のような絵', 'a traditional Japanese woodblock print', 'ukiyo-e style woodblock print'],
   ['s_cut', '切り絵', '紙を重ねた切り絵', 'a layered paper-cut artwork', 'paper cut art, layered paper'],
   ['s_glass', 'ステンドグラス', 'ステンドグラスのような絵', 'a stained-glass style artwork', 'stained glass style'],
   ['s_anime', 'アニメ風', 'アニメ風のイラスト', 'an anime-style illustration', 'anime style, cel shading'],
   ['s_manga', '白黒の漫画', '白黒の漫画のコマのような絵', 'a black-and-white manga panel', 'manga, monochrome, screentone'],
   ['s_chibi', 'デフォルメ（ちびキャラ）', '頭を大きくデフォルメしたかわいいイラスト', 'a cute chibi-style illustration', 'chibi, super deformed'],
   ['s_book', '絵本のイラスト', 'あたたかい絵本のイラスト', 'a warm picture-book illustration', "children's book illustration"],
   ['s_line', '線画', 'すっきりした線画', 'a clean line drawing', 'line art'],
   ['s_flat', 'フラットデザイン', 'シンプルなフラットデザインのイラスト', 'a simple flat-design illustration', 'flat design, vector, minimal'],
   ['s_iso', 'アイソメトリック', 'ななめ上から見たアイソメトリックのイラスト', 'an isometric illustration', 'isometric illustration'],
   ['s_icon', '図解・アイコン', '説明用のシンプルな図解', 'a clean explanatory diagram-style illustration', 'infographic, clean icon style'],
   ['s_retro', 'レトロなポスター', '昔の広告ポスターのような絵', 'a vintage advertising poster', 'vintage poster, retro print'],
   ['s_pop', 'ポップアート', '色の強いポップアート', 'a bold pop-art illustration', 'pop art'],
   ['s_cyber', 'サイバーパンク', 'ネオンが光るサイバーパンクの絵', 'a neon-lit cyberpunk artwork', 'cyberpunk, neon'],
   ['s_3d', 'やわらかい 3D の CG', 'やわらかい 3D の CG', 'a soft 3D render', '3d render, soft lighting'],
   ['s_r3d', 'リアルな 3D の CG', '実物のようにリアルな 3D の CG', 'a photorealistic 3D render', 'photorealistic 3d render'],
   ['s_lowpoly', 'ローポリ', '角ばった面でできたローポリの 3D', 'a low-poly 3D illustration', 'low poly'],
   ['s_clay', 'ねんど（クレイ）', 'ねんどで作ったような立体', 'a claymation-style figure', 'claymation, clay figure'],
   ['s_fig', 'フィギュア風', '小さなフィギュアを撮ったような画像', 'a photo of a small collectible figure', 'figurine, miniature'],
   ['s_pixel', 'ピクセルアート', 'ピクセルアート', 'pixel art', 'pixel art, 16-bit'],
   ['s_voxel', 'ボクセル', '小さな立方体でできたボクセルの絵', 'voxel art', 'voxel art']]),
 dict(k='shoot', t='撮影の種類', one=True, rnd=False, sec='-', opts=[
   ['sp_id', '証明写真・プロフィール', 'プロフィール用の写真のように、背景はすっきりと', 'as a clean profile photo with a simple background', 'profile photo, simple background'],
   ['sp_snap', '自然なスナップ', '自然な瞬間をとらえたスナップ写真のように', 'as a candid snapshot capturing a natural moment', 'candid snapshot'],
   ['sp_street', '街角のスナップ', '街角で偶然撮ったスナップのように', 'as a street snapshot taken in passing', 'street photography'],
   ['sp_studio', 'スタジオ撮影', 'スタジオで照明を整えて撮ったように', 'as a studio shoot with controlled lighting', 'studio photography'],
   ['sp_edit', '雑誌のような写真', '雑誌の写真のように、構図と色を整えて', 'as an editorial magazine photo with refined composition and color', 'editorial photography'],
   ['sp_fashion', 'ファッション写真', 'ファッション写真のように、服の形と素材がよく見えるように', 'as a fashion photo that clearly shows the cut and fabric of the clothes', 'fashion photography'],
   ['sp_sport', 'スポーツ写真', 'スポーツ写真のように、動きの一瞬を止めて', 'as a sports photo freezing a moment of action', 'sports photography'],
   ['sp_event', 'イベントの記録', '式典やイベントの記録写真のように', 'as an event photo documenting the occasion', 'event photography'],
   ['sp_prod', '商品写真', '商品写真のように、形と質感がよく分かるように', 'as a product photo that clearly shows the shape and texture', 'product photography'],
   ['sp_food', '料理写真', '料理写真のように、湯気やつやが分かるように', 'as a food photo that shows steam and glossy texture', 'food photography'],
   ['sp_arch', '建物・室内の写真', '建物や室内の写真のように、たての線をまっすぐに保って', 'as an architectural photo with straight vertical lines', 'architectural photography'],
   ['sp_aerial', '空から（空撮）', '空から見下ろした空撮の写真のように', 'as an aerial photograph', 'aerial photography'],
   ['sp_macro', '接写', '小さな物に寄った接写の写真のように', 'as a close-up macro photograph', 'macro photography'],
   ['sp_doc', '資料・図鑑用', '資料や図鑑に使えるように、全体と特徴がはっきり分かるように', 'as a reference image for a guidebook, showing the whole subject and its features clearly', 'reference photo, clear details']]),
 dict(k='what', t='主題をくわしく（自由に）', sec='-', free='例：研修の講師／白い陶器のマグカップ／海辺の灯台'),

 # ---------------- 2 人物 ----------------
 dict(k='num', t='人数', one=True, on=P, subj=True, opts=[
   ['n1', '1人', '1人の', 'one', 'solo, 1person'], ['n2', '2人', '2人の', 'two', '2people'],
   ['n3', '3〜4人', '3〜4人の', 'a small group of three or four', 'small group'], ['n5', '5人以上の集団', '大勢の', 'a large group of', 'crowd, group of people']]),
 dict(k='rel', t='2人以上の関係', one=True, on=P, subj=True, when={'num': ['n2', 'n3', 'n5']}, opts=[
   ['rl_cow', '同僚', '同僚どうしの', 'coworkers', 'coworkers'], ['rl_boss', '上司と部下', '上司と部下の', 'a manager and a team member', 'boss and employee'],
   ['rl_teach', '講師と受講者', '講師と受講者の', 'an instructor and trainees', 'instructor and trainees'], ['rl_shop', '店員とお客さま', '店員とお客さまの', 'a shop clerk and a customer', 'clerk and customer'],
   ['rl_fam', '家族', '家族の', 'family members', 'family'], ['rl_friend', '友人', '友人どうしの', 'friends', 'friends'],
   ['rl_couple', '夫婦・パートナー', '夫婦の', 'a married couple', 'couple'], ['rl_team', 'チーム', 'ひとつのチームの', 'members of one team', 'team']]),
 dict(k='age', t='年代', one=True, on=P, subj=True, kp='face', opts=[
   ['g20a', '20代前半', '20代前半の', 'in their early twenties', 'early 20s'], ['g20b', '20代後半', '20代後半の', 'in their late twenties', 'late 20s'],
   ['g30', '30代', '30代の', 'in their thirties', '30s'], ['g40', '40代', '40代の', 'in their forties', '40s'], ['g50', '50代', '50代の', 'in their fifties', '50s'],
   ['g60', '60代', '60代の', 'in their sixties', '60s'], ['g70', '70代以上', '70代以上の', 'in their seventies or older', 'elderly']]),
 dict(k='region', t='顔立ち（地域）', one=True, on=P, subj=True, kp='face', opts=[
   ['rg_jp', '日本人', '日本人の', 'Japanese', 'japanese'], ['rg_ea', '東アジア系', '東アジア系の', 'East Asian', 'east asian'],
   ['rg_sea', '東南アジア系', '東南アジア系の', 'Southeast Asian', 'southeast asian'], ['rg_sa', '南アジア系', '南アジア系の', 'South Asian', 'south asian'],
   ['rg_eu', 'ヨーロッパ系', 'ヨーロッパ系の', 'European', 'european'], ['rg_af', 'アフリカ系', 'アフリカ系の', 'African', 'african'],
   ['rg_me', '中東系', '中東系の', 'Middle Eastern', 'middle eastern'], ['rg_la', '中南米系', '中南米系の', 'Latin American', 'latin american'],
   ['rg_mix', 'いろいろなルーツ（2人以上）', 'いろいろなルーツをもつ', 'of diverse backgrounds', 'diverse']]),
 dict(k='skint', t='肌の色', one=True, on=P, sec='face', kp='face', opts=[
   ['st_fair', '色白', '色白の肌', 'fair skin', 'fair skin'], ['st_light', '明るい', '明るい肌の色', 'light skin', 'light skin'], ['st_med', '中間', '中間の肌の色', 'medium skin tone', 'medium skin'],
   ['st_olive', 'オリーブ', 'オリーブがかった肌の色', 'olive skin', 'olive skin'], ['st_tan', '小麦色', '小麦色の肌', 'tan skin', 'tan skin'],
   ['st_brown', '褐色', '褐色の肌', 'brown skin', 'brown skin'], ['st_deep', '濃い褐色', '濃い褐色の肌', 'deep brown skin', 'dark skin']]),
 dict(k='height', t='身長', one=True, on=P, sec='body', kp='body', opts=[
   ['ht_s', '小柄', '小柄', 'petite', 'petite'], ['ht_m', 'ふつう', '平均的な身長', 'average height', 'average height'],
   ['ht_t', '背が高い', '背が高い', 'tall', 'tall'], ['ht_vt', 'とても背が高い', 'とても背が高い', 'very tall', 'very tall']]),
 dict(k='build', t='体格', one=True, on=P, sec='body', kp='body', opts=[
   ['bd_slim', '細身', '細身の体格', 'a slim build', 'slim'], ['bd_slender', 'すらりとした', 'すらりとした体格', 'a slender, long-limbed build', 'slender'],
   ['bd_avg', 'ふつう', 'ふつうの体格', 'an average build', 'average build'], ['bd_toned', '引きしまった', '引きしまった体格', 'a toned build', 'toned'],
   ['bd_ath', '運動選手のよう', '運動選手のような体格', 'an athletic build', 'athletic'], ['bd_musc', '筋肉質', '筋肉質の体格', 'a muscular build', 'muscular'],
   ['bd_stocky', 'がっしり', 'がっしりした体格', 'a sturdy, broad build', 'stocky, broad shoulders'], ['bd_soft', 'ややふくよか', 'ややふくよかな体格', 'a slightly full build', 'slightly chubby'],
   ['bd_plus', 'ふくよか', 'ふくよかな体格', 'a full-figured build', 'plus-size'], ['bd_large', '大柄', '大柄な体格', 'a large, big-boned build', 'large build']]),
 dict(k='prop', t='頭身（イラスト向け）', one=True, on=P, sec='body', kp='body', opts=[
   ['pr2', '2頭身', '2頭身のデフォルメ', 'a two-heads-tall chibi proportion', 'chibi proportions'], ['pr3', '3頭身', '3頭身', 'a three-heads-tall proportion', '3 heads tall'],
   ['pr5', '5頭身', '5頭身', 'a five-heads-tall proportion', '5 heads tall'], ['pr7', '7頭身（リアル）', '7頭身のリアルな体のつり合い', 'realistic seven-heads-tall proportions', 'realistic proportions'],
   ['pr8', '8頭身（すらり）', '8頭身のすらりとしたつり合い', 'elongated eight-heads-tall proportions', 'tall proportions']]),
 dict(k='posture', t='姿勢', one=True, on=P, sec='body', opts=[
   ['po_str', '背筋がのびた', '背筋がのびた姿勢', 'upright posture', 'upright posture'], ['po_relax', '力を抜いた', '力を抜いた自然な姿勢', 'a relaxed, natural posture', 'relaxed posture'],
   ['po_proud', '堂々とした', '胸をはった堂々とした姿勢', 'a confident posture with the chest open', 'confident posture'], ['po_lean', '少し前かがみ', '少し前かがみの姿勢', 'leaning slightly forward', 'leaning forward'],
   ['po_slouch', '少し猫背', '少し猫背の姿勢', 'slightly slouched', 'slouching']]),

 # ---------------- 3 顔 ----------------
 dict(k='fshape', t='輪郭', one=True, on=P, sec='face', kp='face', opts=[
   ['fs_oval', '卵形', '卵形の輪郭', 'an oval face', 'oval face'], ['fs_round', '丸顔', '丸顔', 'a round face', 'round face'], ['fs_long', '面長', '面長の顔', 'a long face', 'long face'],
   ['fs_square', '四角い（エラがはる）', 'エラのはった四角い輪郭', 'a square face with a defined jaw', 'square jaw'], ['fs_heart', '逆三角形（あごが細い）', 'あごの細い逆三角形の輪郭', 'a heart-shaped face with a narrow chin', 'heart-shaped face'],
   ['fs_dia', 'ひし形（頬骨が高い）', '頬骨の高いひし形の輪郭', 'a diamond-shaped face with high cheekbones', 'diamond face, high cheekbones']]),
 dict(k='eye', t='目の形', one=True, on=P, sec='face', kp='face', opts=[
   ['ey_almond', '切れ長', '切れ長の目', 'almond-shaped, narrow eyes', 'narrow eyes'], ['ey_round', '丸い目', '丸い目', 'round eyes', 'round eyes'],
   ['ey_big', '大きな目', '大きな目', 'large eyes', 'large eyes'], ['ey_small', '小さめの目', '小さめの目', 'small eyes', 'small eyes'],
   ['ey_down', 'たれ目', '目じりが少し下がった目', 'gently downturned eyes', 'droopy eyes'], ['ey_up', 'つり目', '目じりが少し上がった目', 'slightly upturned eyes', 'upturned eyes'],
   ['ey_mono', '一重', '一重の目', 'monolid eyes', 'monolid'], ['ey_hood', '奥二重', '奥二重の目', 'hooded eyes with a subtle crease', 'hooded eyes'],
   ['ey_dbl', 'くっきりした二重', 'くっきりした二重の目', 'eyes with a clear double-eyelid crease', 'double eyelids']]),
 dict(k='brow', t='眉', one=True, on=P, sec='face', kp='face', opts=[
   ['br_nat', '自然な眉', '自然な形の眉', 'natural eyebrows', 'natural eyebrows'], ['br_str', '太めでまっすぐ', '太めでまっすぐな眉', 'thick, straight eyebrows', 'thick straight eyebrows'],
   ['br_thin', '細め', '細めの眉', 'thin eyebrows', 'thin eyebrows'], ['br_arch', 'ゆるいアーチ', 'ゆるいアーチの眉', 'softly arched eyebrows', 'arched eyebrows'],
   ['br_bold', '濃い眉', '濃い眉', 'bold, dark eyebrows', 'bold eyebrows'], ['br_short', '短めの眉', '短めの眉', 'short eyebrows', 'short eyebrows']]),
 dict(k='eyecol', t='瞳の色', one=True, on=P, sec='face', kp='face', opts=[
   ['ec_bk', '黒', '黒い瞳', 'black eyes', 'black eyes'], ['ec_dbr', 'こげ茶', 'こげ茶の瞳', 'dark brown eyes', 'dark brown eyes'], ['ec_lbr', '明るい茶', '明るい茶色の瞳', 'light brown eyes', 'light brown eyes'],
   ['ec_am', '琥珀色', '琥珀色の瞳', 'amber eyes', 'amber eyes'], ['ec_hz', 'ヘーゼル', 'ヘーゼルの瞳', 'hazel eyes', 'hazel eyes'], ['ec_bl', '青', '青い瞳', 'blue eyes', 'blue eyes'],
   ['ec_gr', '緑', '緑の瞳', 'green eyes', 'green eyes'], ['ec_gy', '灰色', '灰色の瞳', 'gray eyes', 'gray eyes']]),
 dict(k='nose', t='鼻', one=True, on=P, sec='face', kp='face', opts=[
   ['ns_high', '鼻すじが通った', '鼻すじの通った鼻', 'a straight, high nose bridge', 'high nose bridge'], ['ns_small', '小さな鼻', '小さな鼻', 'a small nose', 'small nose'],
   ['ns_round', '丸みのある', '丸みのある鼻', 'a rounded nose', 'round nose'], ['ns_wide', '小鼻が広い', '小鼻の広い鼻', 'a wide nose', 'wide nose'], ['ns_aqui', 'わし鼻', '少しわし鼻', 'a slightly aquiline nose', 'aquiline nose']]),
 dict(k='lips', t='口元', one=True, on=P, sec='face', kp='face', opts=[
   ['lp_thin', 'うすい唇', 'うすい唇', 'thin lips', 'thin lips'], ['lp_full', 'ふっくらした唇', 'ふっくらした唇', 'full lips', 'full lips'],
   ['lp_wide', '大きな口', '大きな口', 'a wide mouth', 'wide mouth'], ['lp_small', '小さな口', '小さな口', 'a small mouth', 'small mouth'], ['lp_up', '口角が上がった', '口角の上がった口元', 'upturned corners of the mouth', 'upturned mouth corners']]),
 dict(k='fmark', t='顔の特徴', on=P, sec='face', kp='face', opts=[
   ['fm_freck', 'そばかす', 'うすいそばかす', 'light freckles', 'freckles'], ['fm_mole', '目元のほくろ', '目元の小さなほくろ', 'a small beauty mark near the eye', 'mole under eye'],
   ['fm_mole2', '口元のほくろ', '口元の小さなほくろ', 'a small beauty mark near the mouth', 'mole near mouth'], ['fm_dimple', 'えくぼ', 'えくぼ', 'dimples', 'dimples'],
   ['fm_line', '笑いじわ', '目じりの笑いじわ', 'laugh lines at the corners of the eyes', 'laugh lines'], ['fm_cheek', '高い頬骨', '高い頬骨', 'high cheekbones', 'high cheekbones'],
   ['fm_jaw', 'はっきりしたあご', 'はっきりしたあごの線', 'a defined jawline', 'defined jawline'], ['fm_tooth', '八重歯', '笑うと見える八重歯', 'a slightly protruding canine tooth visible when smiling', 'snaggletooth']]),
 dict(k='beard', t='ひげ', one=True, on=['km', 'kp'], sec='face', kp='face', opts=[
   ['be_none', 'ひげなし', 'ひげはきれいにそっている', 'clean-shaven', 'clean-shaven'], ['be_stub', '無精ひげ', 'うっすらとした無精ひげ', 'light stubble', 'stubble'],
   ['be_short', '短く整えたひげ', '短く整えたひげ', 'a short, neatly trimmed beard', 'short beard'], ['be_full', '豊かなあごひげ', '豊かなあごひげ', 'a full beard', 'full beard'],
   ['be_must', '口ひげ', '口ひげ', 'a mustache', 'mustache'], ['be_goatee', 'あごだけのひげ', 'あごだけのひげ', 'a goatee', 'goatee'], ['be_gray', '白いひげ', '白くなったひげ', 'a gray beard', 'gray beard']]),
 dict(k='glasses', t='めがね', one=True, on=P, sec='face', kp='acc', opts=[
   ['gl_thin', '細いメタルフレーム', '細いメタルフレームのめがね', 'thin metal-framed glasses', 'thin metal glasses'], ['gl_round', '丸いフレーム', '丸いフレームのめがね', 'round glasses', 'round glasses'],
   ['gl_black', '黒ぶち', '黒ぶちのめがね', 'thick black-framed glasses', 'black-framed glasses'], ['gl_rimless', 'ふちなし', 'ふちなしのめがね', 'rimless glasses', 'rimless glasses'],
   ['gl_square', '四角いフレーム', '四角いフレームのめがね', 'rectangular glasses', 'rectangular glasses'], ['gl_brow', '上だけふちがある', '上だけふちのあるめがね', 'browline glasses', 'browline glasses'],
   ['gl_sun', 'サングラス', 'サングラス', 'sunglasses', 'sunglasses']]),

 # ---------------- 4 髪 ----------------
 dict(k='hlen', t='髪の長さ', one=True, on=P, sec='hair', kp='hair', opts=[
   ['hl_buzz', 'ごく短い（坊主）', 'ごく短い坊主', 'a buzz cut', 'buzz cut'], ['hl_vs', 'ベリーショート', 'ベリーショート', 'very short hair', 'very short hair'],
   ['hl_s', 'ショート', 'ショート', 'short hair', 'short hair'], ['hl_bob', 'ボブ', 'ボブ', 'a bob', 'bob cut'], ['hl_m', 'ミディアム（肩まで）', '肩までの長さ', 'shoulder-length hair', 'medium hair'],
   ['hl_semi', 'セミロング', 'セミロング', 'hair just past the shoulders', 'semi-long hair'], ['hl_l', 'ロング', 'ロング', 'long hair', 'long hair'], ['hl_vl', 'とても長い', '腰まで届く長い髪', 'very long, waist-length hair', 'very long hair']]),
 dict(k='hstyle', t='髪型（カット・形）', on=P, sec='hair', kp='hair', mo=['hs_two', 'hs_fade', 'hs_back', 'hs_73', 'hs_spike', 'hs_mohi', 'hs_crew'], opts=[
   ['hs_str', 'ストレート', 'まっすぐな髪', 'straight hair', 'straight hair'], ['hs_wave', 'ゆるいウェーブ', 'ゆるいウェーブ', 'soft waves', 'wavy hair'],
   ['hs_curl', 'カール', 'くるくるとしたカール', 'curly hair', 'curly hair'], ['hs_perm', 'パーマ', 'ゆるいパーマ', 'a loose perm', 'permed hair'],
   ['hs_wolf', 'ウルフカット', 'ウルフカット', 'a wolf cut', 'wolf cut'], ['hs_layer', 'レイヤー', '段を入れたレイヤーカット', 'a layered cut', 'layered hair'],
   ['hs_mash', 'マッシュ', '丸みのあるマッシュ', 'a rounded mushroom cut', 'mushroom cut'], ['hs_center', 'センター分け', 'センター分け', 'a center part', 'center part'],
   ['hs_side', 'サイド分け', '横で分けた髪', 'a side part', 'side part'],
   ['hs_two', 'ツーブロック', 'ツーブロック', 'an undercut', 'undercut'], ['hs_fade', '刈り上げ（フェード）', '横を短く刈り上げたフェード', 'a fade with short sides', 'fade haircut'],
   ['hs_back', 'オールバック', 'オールバック', 'slicked-back hair', 'slicked back hair'], ['hs_73', '七三分け', '七三分け', 'a classic side-parted cut', 'side-parted short hair'],
   ['hs_spike', 'ツンツン立てる', 'ツンツンと立てた髪', 'spiky hair', 'spiky hair'], ['hs_mohi', 'ソフトモヒカン', 'ソフトモヒカン', 'a short faux-hawk', 'faux hawk'], ['hs_crew', '短髪（クルーカット）', '短く整えたクルーカット', 'a crew cut', 'crew cut']]),
 dict(k='harr', t='まとめ方', one=True, on=P, sec='hair', kp='hair', fo=['ha_pony', 'ha_low', 'ha_bun', 'ha_chig', 'ha_half', 'ha_braid', 'ha_fish', 'ha_updo'], mo=['ha_mbun'], opts=[
   ['ha_down', 'おろす', '髪はおろしている', 'hair worn down', 'hair down'], ['ha_ear', '耳にかける', '髪を耳にかけている', 'hair tucked behind the ears', 'hair behind ear'],
   ['ha_pony', 'ポニーテール', 'ポニーテール', 'a ponytail', 'ponytail'], ['ha_low', '低い位置で結ぶ', '低い位置でひとつに結んでいる', 'a low ponytail', 'low ponytail'],
   ['ha_bun', 'お団子', '高い位置のお団子', 'a high bun', 'hair bun'], ['ha_chig', 'シニヨン（低いお団子）', '低い位置のシニヨン', 'a low chignon', 'chignon'],
   ['ha_half', 'ハーフアップ', 'ハーフアップ', 'a half-up hairstyle', 'half updo'], ['ha_braid', '三つ編み', '三つ編み', 'a braid', 'braid'],
   ['ha_fish', '編みこみ', '編みこみ', 'a woven braid along the head', 'french braid'], ['ha_updo', 'アップスタイル', 'きちんとしたアップスタイル', 'an elegant updo', 'updo'],
   ['ha_side', '片側に流す', '片側に流している', 'swept over one shoulder', 'hair over one shoulder'], ['ha_mbun', 'まとめ髪（マンバン）', '後ろで小さくまとめている', 'a man bun', 'man bun']]),
 dict(k='bang', t='前髪', one=True, on=P, sec='hair', kp='hair', opts=[
   ['bg_none', '前髪なし', '前髪を上げておでこを出す', 'no bangs, forehead visible', 'no bangs, forehead'], ['bg_short', '短い前髪', '眉より上の短い前髪', 'short bangs above the eyebrows', 'short bangs'],
   ['bg_full', 'そろえた前髪', 'まっすぐ切りそろえた前髪', 'straight-cut full bangs', 'blunt bangs'], ['bg_see', 'シースルー前髪', 'すき間のあるうすい前髪', 'wispy see-through bangs', 'see-through bangs'],
   ['bg_side', '流した前髪', '横に流した前髪', 'side-swept bangs', 'side-swept bangs'], ['bg_cen', '真ん中で分ける', '真ん中で分けた前髪', 'center-parted bangs', 'center part bangs'],
   ['bg_long', '目にかかる長さ', '目にかかる長い前髪', 'long bangs falling over the eyes', 'long bangs'], ['bg_back', 'かきあげる', '後ろにかきあげた前髪', 'hair swept back from the face', 'swept back hair']]),
 dict(k='htex', t='髪の質感', one=True, on=P, sec='hair', kp='hair', opts=[
   ['tx_silk', 'さらさら', 'さらさらの質感', 'silky texture', 'silky hair'], ['tx_shine', 'つや', 'つやのある髪', 'glossy hair', 'glossy hair'],
   ['tx_soft', 'ふんわり', 'ふんわりした髪', 'soft, airy volume', 'fluffy hair'], ['tx_wet', 'ウェット', 'ぬれたようなウェットな質感', 'a wet-look finish', 'wet look hair'],
   ['tx_matte', 'ドライでマット', 'ドライでマットな質感', 'a dry, matte texture', 'matte hair'], ['tx_frizz', '少しうねる', '少しうねりのある髪', 'slightly frizzy texture', 'frizzy hair'],
   ['tx_coily', '細かいカール（コイリー）', '細かくちぢれたコイリーヘア', 'tightly coiled hair', 'coily hair'], ['tx_thick', '多くて太い', '量が多く太い髪', 'thick, dense hair', 'thick hair'], ['tx_fine', '細くやわらかい', '細くやわらかい髪', 'fine, soft hair', 'fine hair']]),
 dict(k='hcol', t='髪の色', one=True, on=P, sec='hair', kp='hcol', opts=[
   ['hc_bk', '黒', '黒髪', 'black', 'black hair'], ['hc_dbr', 'こげ茶', 'こげ茶色の髪', 'dark brown', 'dark brown hair'], ['hc_br', '明るい茶', '明るい茶色の髪', 'light brown', 'light brown hair'],
   ['hc_ash', 'アッシュ', 'くすんだアッシュ系の髪', 'ash brown', 'ash brown hair'], ['hc_blonde', '金髪', '金髪', 'blonde', 'blonde hair'], ['hc_plat', 'プラチナブロンド', 'プラチナブロンドの髪', 'platinum blonde', 'platinum blonde hair'],
   ['hc_red', '赤毛', '赤毛', 'red', 'red hair'], ['hc_cop', '銅色', '銅色の髪', 'copper', 'copper hair'], ['hc_gr', 'グレー', 'グレーの髪', 'gray', 'gray hair'],
   ['hc_white', '白髪', '白髪', 'white', 'white hair'], ['hc_sv', '銀色', '銀色の髪', 'silver', 'silver hair'], ['hc_pink', 'ピンク', 'ピンクの髪', 'pink', 'pink hair'],
   ['hc_blue', '青', '青い髪', 'blue', 'blue hair'], ['hc_green', '緑', '緑の髪', 'green', 'green hair'], ['hc_purple', '紫', '紫の髪', 'purple', 'purple hair']]),
 dict(k='hcol2', t='色の入れ方', one=True, on=P, sec='hair', kp='hcol', opts=[
   ['c2_inner', 'インナーカラー', '内側だけ別の色のインナーカラー', 'a hidden inner layer of a different color', 'inner color hair'], ['c2_mesh', 'メッシュ（すじ状）', 'すじ状に入れたメッシュ', 'streaked highlights', 'streaked hair'],
   ['c2_grad', 'グラデーション', '毛先に向かうグラデーション', 'an ombré gradient toward the ends', 'ombre hair'], ['c2_tips', '毛先だけ', '毛先だけに入れた色', 'color only on the tips', 'dyed tips'],
   ['c2_root', '根元が地毛（のびてきた）', '根元に地毛の色がのびてきた', 'visible natural-color roots growing out', 'grown-out roots'], ['c2_gray', '白髪まじり', '白髪まじり', 'salt-and-pepper', 'salt and pepper hair']]),
 dict(k='hacc', t='髪飾り', on=P, sec='hair', kp='acc', opts=[
   ['hk_pin', 'ヘアピン', 'ヘアピン', 'hair pins', 'hairpin'], ['hk_band', 'カチューシャ', 'カチューシャ', 'a headband', 'headband'], ['hk_clip', 'バレッタ・クリップ', 'ヘアクリップ', 'a hair clip', 'hair clip'],
   ['hk_scr', 'シュシュ', 'シュシュ', 'a scrunchie', 'scrunchie'], ['hk_ribbon', 'リボン', '髪のリボン', 'a hair ribbon', 'hair ribbon'], ['hk_kan', 'かんざし', 'かんざし', 'a kanzashi hairpin', 'kanzashi'],
   ['hk_flower', '花飾り', '髪の花飾り', 'a flower hair ornament', 'hair flower'], ['hk_turban', 'ヘアバンド（太め）', '太めのヘアバンド', 'a wide fabric headband', 'wide headband']]),

 # ---------------- 5 メイク・肌 ----------------
 dict(k='makeup', t='メイク', on=['kf', 'kp'], sec='look', opts=[
   ['mk_none', 'メイクなし', 'メイクはしていない', 'no makeup', 'no makeup'], ['mk_light', 'うすいメイク', 'すっぴんに近いうすいメイク', 'very light, barely-there makeup', 'light makeup'],
   ['mk_nat', 'ナチュラル', 'ナチュラルなメイク', 'natural makeup', 'natural makeup'], ['mk_biz', 'きちんとした', '仕事向けのきちんとしたメイク', 'polished, professional makeup', 'professional makeup'],
   ['mk_bold', 'はっきりした', '目元と口元をはっきりさせたメイク', 'bold, defined makeup', 'bold makeup'], ['mk_cheek', '血色のある頬', '血色のある頬', 'a healthy flush on the cheeks', 'blush'],
   ['mk_brown', 'ブラウン系', 'ブラウン系のアイシャドウ', 'warm brown eyeshadow', 'brown eyeshadow'], ['mk_nude', '落ち着いた口紅', '落ち着いた色の口紅', 'muted, neutral lipstick', 'nude lipstick'],
   ['mk_coral', 'コーラル系', 'コーラル系の口紅', 'coral lipstick', 'coral lipstick'], ['mk_red', '赤い口紅', '赤い口紅', 'red lipstick', 'red lipstick'], ['mk_gloss', 'つやのある唇', 'つやのある唇', 'glossy lips', 'glossy lips'],
   ['mk_line', 'はっきりしたアイライン', 'はっきりしたアイライン', 'defined eyeliner', 'eyeliner'], ['mk_shine', 'きらめくアイシャドウ', '細かくきらめくアイシャドウ', 'subtle shimmer eyeshadow', 'shimmer eyeshadow']]),
 dict(k='skin', t='肌の質感', on=P, sec='look', opts=[
   ['sk_pore', '毛穴まで自然', '毛穴まで見える自然な肌', 'natural skin with visible pores', 'skin pores, natural skin'], ['sk_glow', 'つや', 'つやのある肌', 'skin with a healthy glow', 'glowing skin'],
   ['sk_matte', 'さらっとしたマット', 'さらっとしたマットな肌', 'smooth matte skin', 'matte skin'], ['sk_tan', '日焼け', '日に焼けた肌', 'sun-tanned skin', 'tanned skin'],
   ['sk_blush', '頬の赤み', '頬が少し赤い', 'a slight natural redness on the cheeks', 'rosy cheeks'], ['sk_age', '年齢に合ったしわ', '年齢に合った自然なしわ', 'natural, age-appropriate fine lines', 'natural wrinkles'],
   ['sk_real', '修正しすぎない', '修正しすぎない、写真らしい肌', 'skin that is not over-retouched, true to a real photo', 'no airbrushing, realistic skin']]),

 # ---------------- 6 服装 ----------------
 dict(k='wtheme', t='服装のテーマ', one=True, on=P, sec='wear', kp='wear', opts=[
   ['wt_suit', 'スーツ', 'スーツ', 'a tailored suit', 'suit'], ['wt_bc', 'ビジネスカジュアル', 'ジャケットを合わせたビジネスカジュアル', 'business casual with a blazer', 'business casual'],
   ['wt_office', 'オフィスカジュアル', 'オフィスカジュアル', 'smart office-casual clothes', 'office casual'], ['wt_casual', 'カジュアル', 'カジュアルな服', 'casual clothes', 'casual clothes'],
   ['wt_smart', 'きれいめカジュアル', 'きれいめのカジュアル', 'smart casual clothes', 'smart casual'], ['wt_street', 'ストリート', 'ストリート系の服', 'streetwear', 'streetwear'],
   ['wt_outdoor', 'アウトドア', 'アウトドアの服', 'outdoor gear', 'outdoor clothing'], ['wt_sport', 'スポーツウェア', 'スポーツウェア', 'athletic sportswear', 'sportswear'],
   ['wt_formal', 'フォーマル・パーティー', 'フォーマルなパーティーの装い', 'formal evening attire', 'formal wear'], ['wt_kimono', '着物', '落ち着いた色の着物', 'a kimono in muted colors', 'kimono'],
   ['wt_yukata', '浴衣', '夏の浴衣', 'a summer yukata', 'yukata'], ['wt_hakama', '袴', '袴', 'a hakama', 'hakama'], ['wt_work', '作業着', '作業着', 'work clothes', 'workwear'],
   ['wt_room', 'ルームウェア', 'くつろいだルームウェア', 'comfortable loungewear', 'loungewear'], ['wt_vintage', 'ヴィンテージ', 'ヴィンテージの服', 'vintage clothing', 'vintage fashion'],
   ['wt_mode', 'モード（黒が多い）', '黒を多く使ったモードな服', 'avant-garde fashion in mostly black', 'avant-garde fashion, black'], ['wt_minimal', 'ミニマル', '飾りの少ないミニマルな服', 'minimalist clothing', 'minimalist fashion'],
   ['wt_fantasy', 'ファンタジーの衣装', 'ファンタジーの世界の衣装（騎士や魔法使いのような）', 'a fantasy costume, like a knight or a wizard', 'fantasy costume'],
   ['wt_sf', '近未来・SF', '近未来の SF の服', 'a futuristic sci-fi outfit', 'sci-fi outfit'], ['wt_edo', '昔の日本（江戸時代風）', '江戸時代のような和装', 'Edo-period Japanese clothing', 'edo period clothing'],
   ['wt_steam', 'スチームパンク', 'スチームパンクの服', 'a steampunk outfit', 'steampunk outfit']]),
 dict(k='job', t='職業の服', one=True, on=P, sec='wear', kp='wear', opts=[
   ['jb_doctor', '医師', '白衣を着た医師の服装', 'a doctor in a white coat', 'doctor, white coat'], ['jb_nurse', '看護師', '看護師のスクラブ', 'nurse scrubs', 'nurse scrubs'],
   ['jb_care', '介護職', '介護職のポロシャツとエプロン', 'a caregiver uniform with a polo shirt and apron', 'caregiver uniform'], ['jb_chef', '料理人', '白いコックコートとエプロン', 'a white chef jacket and apron', 'chef uniform'],
   ['jb_barista', 'バリスタ', 'バリスタのエプロン', 'a barista apron', 'barista apron'], ['jb_shop', '店員', '店員の制服とエプロン', 'a shop staff uniform with an apron', 'shop clerk uniform'],
   ['jb_factory', '工場の作業員', '工場の作業着とヘルメット', 'factory work clothes and a hard hat', 'factory worker, hard hat'], ['jb_build', '建設現場', '安全ベストとヘルメット', 'a high-visibility vest and hard hat', 'construction worker, safety vest'],
   ['jb_ware', '倉庫・物流', '倉庫の作業着と安全ベスト', 'warehouse work clothes with a safety vest', 'warehouse worker, safety vest'], ['jb_mech', '整備士', '整備士のつなぎ', 'mechanic coveralls', 'mechanic coveralls'],
   ['jb_lab', '研究者', '白衣と保護めがね', 'a lab coat and safety goggles', 'scientist, lab coat'], ['jb_eng', 'IT エンジニア', 'シンプルなシャツと首から下げた社員証', 'a simple shirt with an ID badge on a lanyard', 'it engineer, id badge'],
   ['jb_teacher', '講師・先生', 'きちんとしたジャケット姿の講師', 'an instructor in a neat jacket', 'teacher'], ['jb_pilot', 'パイロット', 'パイロットの制服', 'a pilot uniform', 'pilot uniform'],
   ['jb_ca', '客室乗務員', '客室乗務員の制服', 'a flight attendant uniform', 'flight attendant uniform'], ['jb_station', '駅員', '駅員の制服と帽子', 'a railway staff uniform and cap', 'station staff uniform'],
   ['jb_fire', '消防士', '消防士の防火服', 'firefighter turnout gear', 'firefighter'], ['jb_farm', '農家', '麦わら帽子と長靴の農作業の服', 'farm work clothes with a straw hat and rubber boots', 'farmer, straw hat'],
   ['jb_fish', '漁師', '漁師の防水の服', 'waterproof fisherman gear', 'fisherman'], ['jb_hair', '美容師', '美容師の黒いエプロン', 'a hairdresser in a black apron', 'hairdresser'],
   ['jb_deliv', '配達員', '配達員の制服とキャップ', 'a delivery uniform and cap', 'delivery worker'], ['jb_astro', '宇宙飛行士', '宇宙服', 'an astronaut suit', 'astronaut suit']]),
 dict(k='top', t='トップス', on=P, sec='wear', kp='wear', fo=['tp_blouse'], opts=[
   ['tp_shirt', 'シャツ', 'シャツ', 'a button-up shirt', 'shirt'], ['tp_blouse', 'ブラウス', 'ブラウス', 'a blouse', 'blouse'], ['tp_tee', 'T シャツ', '無地の T シャツ', 'a plain T-shirt', 't-shirt'],
   ['tp_polo', 'ポロシャツ', 'ポロシャツ', 'a polo shirt', 'polo shirt'], ['tp_knit', 'ニット', 'ニットのセーター', 'a knit sweater', 'knit sweater'], ['tp_turtle', 'タートルネック', 'タートルネック', 'a turtleneck', 'turtleneck'],
   ['tp_card', 'カーディガン', 'カーディガン', 'a cardigan', 'cardigan'], ['tp_hood', 'パーカー', 'パーカー', 'a hoodie', 'hoodie'], ['tp_sweat', 'スウェット', 'スウェット', 'a sweatshirt', 'sweatshirt'],
   ['tp_vest', 'ベスト', 'ベスト', 'a vest', 'vest'], ['tp_denim', 'デニムシャツ', 'デニムシャツ', 'a denim shirt', 'denim shirt'], ['tp_flannel', 'ネルシャツ', 'ネルシャツ', 'a flannel shirt', 'flannel shirt']]),
 dict(k='outer', t='上着', one=True, on=P, sec='wear', kp='wear', opts=[
   ['ot_jacket', 'テーラードジャケット', 'テーラードジャケット', 'a tailored blazer', 'blazer'], ['ot_trench', 'トレンチコート', 'トレンチコート', 'a trench coat', 'trench coat'],
   ['ot_chester', 'チェスターコート', 'チェスターコート', 'a long tailored overcoat', 'overcoat'], ['ot_down', 'ダウンジャケット', 'ダウンジャケット', 'a puffer down jacket', 'down jacket'],
   ['ot_leather', 'レザージャケット', 'レザージャケット', 'a leather jacket', 'leather jacket'], ['ot_denim', 'デニムジャケット', 'デニムジャケット', 'a denim jacket', 'denim jacket'],
   ['ot_blouson', 'ブルゾン', 'ブルゾン', 'a bomber jacket', 'bomber jacket'], ['ot_mount', 'マウンテンパーカー', 'マウンテンパーカー', 'a hooded shell jacket', 'mountain parka'],
   ['ot_pea', 'ピーコート', 'ピーコート', 'a peacoat', 'peacoat'], ['ot_haori', '羽織', '羽織', 'a haori jacket', 'haori']]),
 dict(k='bottom', t='ボトムス', one=True, on=P, sec='wear', kp='wear', fo=['bt_tight', 'bt_pleat', 'bt_long', 'bt_flare'], opts=[
   ['bt_slacks', 'スラックス', 'スラックス', 'tailored trousers', 'slacks'], ['bt_chino', 'チノパン', 'チノパン', 'chinos', 'chinos'], ['bt_jeans', 'ジーンズ', 'ジーンズ', 'jeans', 'jeans'],
   ['bt_wide', 'ワイドパンツ', 'ワイドパンツ', 'wide-leg trousers', 'wide pants'], ['bt_cargo', 'カーゴパンツ', 'カーゴパンツ', 'cargo pants', 'cargo pants'], ['bt_jog', 'ジョガーパンツ', 'ジョガーパンツ', 'jogger pants', 'joggers'],
   ['bt_short', 'ひざ丈のショートパンツ', 'ひざ丈のショートパンツ', 'knee-length shorts', 'knee-length shorts'],
   ['bt_tight', 'タイトスカート（ひざ丈）', 'ひざ丈のタイトスカート', 'a knee-length pencil skirt', 'knee-length pencil skirt'], ['bt_pleat', 'プリーツスカート（ひざ下）', 'ひざ下のプリーツスカート', 'a below-the-knee pleated skirt', 'midi pleated skirt'],
   ['bt_long', 'ロングスカート', 'ロングスカート', 'a long skirt', 'long skirt'], ['bt_flare', 'フレアスカート（ひざ丈）', 'ひざ丈のフレアスカート', 'a knee-length flared skirt', 'knee-length flared skirt']]),
 dict(k='dress', t='ワンピース・セットアップ', one=True, on=['kf', 'kp'], sec='wear', kp='wear', opts=[
   ['dr_shirt', 'シャツワンピース', 'シャツワンピース', 'a shirt dress', 'shirt dress'], ['dr_knit', 'ニットワンピース', 'ニットワンピース', 'a knit dress', 'knit dress'],
   ['dr_long', 'ロングワンピース', 'ロングワンピース', 'a long dress', 'long dress'], ['dr_jump', 'オールインワン', 'オールインワン', 'a jumpsuit', 'jumpsuit'],
   ['dr_set', 'セットアップ', '上下そろいのセットアップ', 'a matching two-piece set', 'matching set'], ['dr_party', '落ち着いたパーティードレス（ひざ下）', 'ひざ下の落ち着いたパーティードレス', 'an elegant below-the-knee party dress', 'midi dress']]),
 dict(k='shoes', t='靴', one=True, on=P, sec='wear', kp='wear', fo=['sh_pumps'], opts=[
   ['sh_leather', '革靴', '革靴', 'leather shoes', 'leather shoes'], ['sh_loafer', 'ローファー', 'ローファー', 'loafers', 'loafers'], ['sh_sneak', 'スニーカー', 'スニーカー', 'sneakers', 'sneakers'],
   ['sh_boots', 'ブーツ', 'ブーツ', 'boots', 'boots'], ['sh_pumps', 'パンプス', 'パンプス', 'low-heeled pumps', 'pumps'], ['sh_flats', 'フラットシューズ', 'フラットシューズ', 'flat shoes', 'flats'],
   ['sh_sandal', 'サンダル', 'サンダル', 'sandals', 'sandals'], ['sh_safety', '安全靴', '安全靴', 'safety shoes', 'safety boots'], ['sh_geta', '下駄・草履', '下駄', 'geta sandals', 'geta'], ['sh_hike', '登山靴', '登山靴', 'hiking boots', 'hiking boots']]),
 dict(k='wcol', t='服の色', on=P, sec='wear', kp='wear', own=True, jp='服の色は、', jj='と', ep='Clothing colors', opts=[
   ['wc_wh', '白', '白', 'white', 'white clothes'], ['wc_bk', '黒', '黒', 'black', 'black clothes'], ['wc_nv', '紺', '紺', 'navy', 'navy clothes'], ['wc_gy', 'グレー', 'グレー', 'gray', 'gray clothes'],
   ['wc_bg', 'ベージュ', 'ベージュ', 'beige', 'beige clothes'], ['wc_cr', 'アイボリー', 'アイボリー', 'ivory', 'ivory clothes'], ['wc_br', '茶', '茶色', 'brown', 'brown clothes'],
   ['wc_kh', 'カーキ', 'カーキ', 'khaki', 'khaki clothes'], ['wc_gr', '緑', '緑', 'green', 'green clothes'], ['wc_bl', '青', '青', 'blue', 'blue clothes'], ['wc_rd', '赤', '赤', 'red', 'red clothes'],
   ['wc_yl', '黄', '黄色', 'yellow', 'yellow clothes'], ['wc_pk', 'ピンク', 'ピンク', 'pink', 'pink clothes'], ['wc_pp', '紫', '紫', 'purple', 'purple clothes'], ['wc_mute', 'くすんだ色', 'くすんだやさしい色', 'muted soft tones', 'muted colors']]),
 dict(k='wpat', t='服の柄', one=True, on=P, sec='wear', kp='wear', own=True, jp='柄は、', ep='Pattern', opts=[
   ['wp_solid', '無地', '無地', 'solid, no pattern', 'plain'], ['wp_stripe', 'ストライプ', 'ストライプ', 'striped', 'striped'], ['wp_border', 'ボーダー', 'ボーダー（横じま）', 'horizontal stripes', 'horizontal stripes'],
   ['wp_check', 'チェック', 'チェック', 'checked', 'plaid'], ['wp_glen', 'グレンチェック', 'グレンチェック', 'glen check', 'glen plaid'], ['wp_hound', '千鳥格子', '千鳥格子', 'houndstooth', 'houndstooth'],
   ['wp_herr', 'ヘリンボーン', 'ヘリンボーン', 'herringbone', 'herringbone'], ['wp_flower', '花柄', '花柄', 'floral', 'floral pattern'], ['wp_dot', '水玉', '水玉', 'polka-dot', 'polka dots'],
   ['wp_wa', '和柄', '和柄', 'a traditional Japanese pattern', 'japanese pattern'], ['wp_camo', '迷彩', '迷彩', 'camouflage', 'camouflage']]),
 dict(k='wmat', t='服の素材', on=P, sec='wear', kp='wear', own=True, jp='服の素材は、', ep='Fabrics', opts=[
   ['wm_cot', 'コットン', 'コットン', 'cotton', 'cotton'], ['wm_linen', 'リネン', 'リネン', 'linen', 'linen'], ['wm_denim', 'デニム', 'デニム', 'denim', 'denim'], ['wm_wool', 'ウールのニット', 'ウールのニット', 'wool knit', 'wool'],
   ['wm_leather', 'レザー', 'レザー', 'leather', 'leather'], ['wm_silk', 'シルク', 'シルク', 'silk', 'silk'], ['wm_tweed', 'ツイード', 'ツイード', 'tweed', 'tweed'],
   ['wm_nylon', 'ナイロン', 'ナイロン', 'nylon', 'nylon'], ['wm_cord', 'コーデュロイ', 'コーデュロイ', 'corduroy', 'corduroy'], ['wm_fleece', 'フリース', 'フリース', 'fleece', 'fleece']]),
 dict(k='fit', t='着こなし', on=P, sec='wear', kp='wear', own=True, jp='着こなしは、', ep='Styling', mo=['fi_tie'], opts=[
   ['fi_neat', 'きちんと', 'しわのないきちんとした着こなし', 'neat and crisp', 'neat outfit'], ['fi_relax', 'ゆったり', 'ゆったりした着こなし', 'relaxed and loose', 'relaxed fit'],
   ['fi_over', 'オーバーサイズ', 'オーバーサイズ', 'oversized', 'oversized'], ['fi_just', 'ジャストサイズ', '体に合ったジャストサイズ', 'well-fitted', 'well-fitted'],
   ['fi_layer', '重ね着', '重ね着', 'layered', 'layered outfit'], ['fi_tuck', 'すそを入れる', 'シャツのすそをパンツに入れる', 'shirt tucked in', 'tucked in shirt'],
   ['fi_roll', '袖をまくる', '袖をまくる', 'sleeves rolled up', 'rolled up sleeves'], ['fi_open', '前を開ける', '上着の前を開ける', 'jacket worn open', 'open jacket'],
   ['fi_tie', 'ネクタイをゆるめる', 'ネクタイを少しゆるめる', 'tie slightly loosened', 'loosened tie'], ['fi_worn', '着ならした', '着ならして少しやわらかくなった服', 'well-worn, softened clothes', 'worn-in clothes']]),
 dict(k='acc', t='身につけるもの', on=P, sec='acc', kp='acc', opts=[
   ['ac_watch', '腕時計', '腕時計', 'a wristwatch', 'wristwatch'], ['ac_ear', '小さなピアス', '小さなピアス', 'small earrings', 'small earrings'], ['ac_neck', 'シンプルなネックレス', 'シンプルなネックレス', 'a simple necklace', 'simple necklace'],
   ['ac_ring', '指輪', '指輪', 'a ring', 'ring'], ['ac_brace', 'ブレスレット', 'ブレスレット', 'a bracelet', 'bracelet'], ['ac_tie', 'ネクタイ', 'ネクタイ', 'a necktie', 'necktie'],
   ['ac_bow', '蝶ネクタイ', '蝶ネクタイ', 'a bow tie', 'bow tie'], ['ac_chief', 'ポケットチーフ', 'ポケットチーフ', 'a pocket square', 'pocket square'], ['ac_belt', 'ベルト', '革のベルト', 'a leather belt', 'belt'],
   ['ac_cap', 'キャップ', 'キャップ', 'a baseball cap', 'baseball cap'], ['ac_knit', 'ニット帽', 'ニット帽', 'a knit beanie', 'beanie'], ['ac_beret', 'ベレー帽', 'ベレー帽', 'a beret', 'beret'],
   ['ac_hat', 'つばの広い帽子', 'つばの広い帽子', 'a wide-brimmed hat', 'wide-brimmed hat'], ['ac_scarf', 'マフラー・スカーフ', 'マフラー', 'a scarf', 'scarf'], ['ac_glove', '手袋', '手袋', 'gloves', 'gloves'],
   ['ac_mask', 'マスク', '不織布のマスク', 'a surgical face mask', 'face mask'], ['ac_ephone', 'イヤホン', 'ワイヤレスイヤホン', 'wireless earbuds', 'earbuds'], ['ac_head', 'ヘッドセット', 'ヘッドセット', 'a headset', 'headset'],
   ['ac_badge', '名札', '首から下げた名札', 'an ID badge on a lanyard', 'id badge, lanyard'], ['ac_apron', 'エプロン', 'エプロン', 'an apron', 'apron'],
   ['ac_ruck', 'リュック', 'リュック', 'a backpack', 'backpack'], ['ac_tote', 'トートバッグ', 'トートバッグ', 'a tote bag', 'tote bag'], ['ac_brief', 'ブリーフケース', 'ブリーフケース', 'a briefcase', 'briefcase'], ['ac_shoulder', 'ショルダーバッグ', 'ショルダーバッグ', 'a shoulder bag', 'shoulder bag']]),

 # ---------------- 7 表情・ポーズ ----------------
 dict(k='expr', t='表情', one=True, on=P, sec='act', kp='expr', opts=[
   ['e_smile', '自然な笑顔', '自然な笑顔', 'a natural smile', 'gentle smile'], ['e_soft', 'ほほえみ', '口元だけのほほえみ', 'a soft closed-mouth smile', 'slight smile'],
   ['e_laugh', '大きな笑顔', '歯を見せた明るい笑顔', 'a big bright smile', 'laughing'], ['e_shy', 'はにかむ', 'はにかんだ表情', 'a shy smile', 'shy smile'],
   ['e_calm', 'おだやか', 'おだやかな表情', 'a calm expression', 'calm expression'], ['e_serious', 'まじめ', '真剣な表情', 'a serious expression', 'serious expression'],
   ['e_focus', '集中している', '集中した表情', 'a focused expression', 'focused'], ['e_think', '考えている', '考えこんだ表情', 'a thoughtful expression', 'thoughtful'],
   ['e_conf', '自信がある', '自信のある表情', 'a confident expression', 'confident'], ['e_cool', 'クール', 'クールな表情', 'a cool, composed expression', 'cool expression'],
   ['e_surp', 'おどろき', 'おどろいた表情', 'a surprised expression', 'surprised'], ['e_moved', '感動している', '感動した表情', 'a moved, touched expression', 'touched'],
   ['e_relief', 'ほっとした', 'ほっとした表情', 'a relieved expression', 'relieved'], ['e_worry', '困った', '困った表情', 'a worried expression', 'worried'],
   ['e_tired', 'つかれた', 'つかれた表情', 'a tired expression', 'tired'], ['e_sad', '悲しげ', '悲しげな表情', 'a sad expression', 'sad'], ['e_angry', '怒っている', '怒った表情', 'an angry expression', 'angry'],
   ['e_sleepy', '眠そう', '眠そうな表情', 'a sleepy expression', 'sleepy'], ['e_wink', 'ウインク', '片目をつむったウインク', 'a playful wink', 'winking']]),
 dict(k='inten', t='表情・ポーズの強さ', one=True, on=P, sec='act', opts=[
   ['in_low', '控えめ', '表情もポーズも控えめで自然に', 'keep the expression and pose subtle and natural', 'subtle expression'], ['in_mid', 'ふつう', '', '', ''],
   ['in_high', '大きめ', '表情もポーズも大きく、生き生きと', 'make the expression and pose big and lively', 'expressive, dynamic pose']]),
 dict(k='gaze', t='視線', one=True, on=P, sec='act', opts=[
   ['gz_cam', 'カメラを見る', 'カメラを見ている', 'looking straight at the camera', 'looking at viewer'], ['gz_side', '横を見る', '横を見ている', 'looking off to the side', 'looking to the side'],
   ['gz_far', '遠くを見る', '遠くを見つめている', 'gazing into the distance', 'looking into the distance'], ['gz_down', '下を見る', '下を見ている', 'looking down', 'looking down'],
   ['gz_up', '上を見る', '上を見上げている', 'looking up', 'looking up'], ['gz_close', '目を閉じる', '目を閉じている', 'eyes closed', 'eyes closed'],
   ['gz_other', '相手を見る', '話している相手を見ている', 'looking at the other person', 'looking at each other'], ['gz_hand', '手元を見る', '手元を見ている', 'looking at what they are holding', 'looking at hands']]),
 dict(k='facing', t='体の向き', one=True, on=P, sec='act', kp='pose', opts=[
   ['fc_front', '正面', '体は正面を向いている', 'body facing the camera', 'facing viewer'], ['fc_34', 'ななめ45度', '体はななめ45度を向いている', 'body turned at a 45-degree angle', 'three-quarter view'],
   ['fc_side', '真横', '真横を向いている', 'in full profile', 'profile view'], ['fc_back', '後ろ姿', '後ろ姿', 'seen from behind', 'from behind'], ['fc_turn', '振り返る', '肩ごしに振り返っている', 'turning back over the shoulder', 'looking back']]),
 dict(k='pose', t='ポーズ・動作', one=True, on=P, subj=True, kp='pose', opts=[
   ['p_stand', '立つ', 'カメラに向かって立っている', 'standing and facing the camera', 'standing'], ['p_contra', '片足に体重をかける', '片足に体重をかけて立っている', 'standing with weight on one leg', 'contrapposto'],
   ['p_arms', '腕を組む', '腕を組んで立っている', 'standing with arms crossed', 'arms crossed'], ['p_hip', '腰に手', '腰に手を当てて立っている', 'standing with a hand on the hip', 'hand on hip'],
   ['p_pocket', 'ポケットに手', 'ポケットに手を入れて立っている', 'standing with hands in pockets', 'hands in pockets'], ['p_lean', '壁にもたれる', '壁にもたれている', 'leaning against a wall', 'leaning on wall'],
   ['p_walk', '歩く', '前を向いて歩いている', 'walking forward', 'walking'], ['p_run', '走る', '走っている', 'running', 'running'], ['p_jump', 'ジャンプ', '元気にジャンプしている', 'jumping energetically', 'jumping'],
   ['p_sit', '椅子に座る', '椅子に座っている', 'sitting on a chair', 'sitting on chair'], ['p_cross', '足を組んで座る', '足を組んで座っている', 'sitting with legs crossed', 'sitting, legs crossed'],
   ['p_floor', '床に座る', '床に座っている', 'sitting on the floor', 'sitting on floor'], ['p_squat', 'しゃがむ', 'しゃがんでいる', 'crouching down', 'crouching'], ['p_kneel', 'ひざをつく', '片ひざをついている', 'kneeling on one knee', 'kneeling'],
   ['p_relax', 'ソファでくつろぐ', 'ソファでくつろいでいる', 'relaxing on a sofa', 'relaxing on sofa'], ['p_stretch', 'のびをする', '両腕を上げてのびをしている', 'stretching with both arms raised', 'stretching'],
   ['p_wave', '手を振る', '片手を上げて手を振っている', 'waving one hand', 'waving'], ['p_point', '指さす', '何かを指さしている', 'pointing at something', 'pointing'], ['p_bow', 'おじぎ', 'ていねいにおじぎをしている', 'bowing politely', 'bowing'],
   ['p_shake', '握手', '握手をしている', 'shaking hands', 'handshake'], ['p_clap', '拍手', '拍手をしている', 'clapping', 'clapping'], ['p_cheer', 'ガッツポーズ', 'ガッツポーズをしている', 'making a triumphant fist pump', 'fist pump'],
   ['p_think', 'あごに手を当てて考える', 'あごに手を当てて考えている', 'thinking with a hand on the chin', 'hand on chin, thinking'],
   ['p_pc', 'PC 作業', '机でノートパソコンを使っている', 'sitting at a desk working on a laptop', 'using laptop'], ['p_write', 'ノートに書く', 'ノートに書きこんでいる', 'writing in a notebook', 'writing'],
   ['p_explain', '説明する', 'ホワイトボードの前で説明している', 'explaining in front of a whiteboard', 'presenting, whiteboard'], ['p_talk', '話す（2人以上）', '向かい合って話している', 'talking face to face', 'conversation'],
   ['p_phone', '電話する', 'スマホで電話をしている', 'talking on a smartphone', 'phone call'], ['p_read', '本を読む', '本を読んでいる', 'reading a book', 'reading'], ['p_cup', 'カップを持つ', '両手でカップを持っている', 'holding a cup with both hands', 'holding cup'],
   ['p_cook', '料理する', 'キッチンで料理をしている', 'cooking in a kitchen', 'cooking'], ['p_carry', '箱を運ぶ', '段ボール箱を運んでいる', 'carrying a cardboard box', 'carrying box'],
   ['p_check', '点検する', '機械を点検している', 'inspecting a machine', 'inspecting machine'], ['p_scan', '棚の在庫を確かめる', '棚の前で在庫を確かめている', 'checking stock on a shelf', 'checking inventory'],
   ['p_drive', '運転する', '車を運転している', 'driving a car', 'driving'], ['p_photo', '写真を撮る', 'カメラで写真を撮っている', 'taking a photo with a camera', 'taking photo'],
   ['p_guitar', 'ギターを弾く', 'ギターを弾いている', 'playing the guitar', 'playing guitar'], ['p_dance', '踊る', '踊っている', 'dancing', 'dancing']]),
 dict(k='hand', t='手', on=P, sec='act', kp='pose', opts=[
   ['hd_none', '手は写さない', '手は画面に入れない', 'hands kept out of the frame', 'hands out of frame'], ['hd_cheek', '頬に手', '頬に手を当てている', 'a hand resting on the cheek', 'hand on cheek'],
   ['hd_hair', '髪にふれる', '髪にふれている', 'touching their hair', 'touching hair'], ['hd_chin', 'あごに手', 'あごに手を当てている', 'a hand on the chin', 'hand on chin'],
   ['hd_open', '手のひらで示す', '手のひらで何かを示している', 'gesturing with an open palm', 'open palm gesture'], ['hd_peace', 'ピースサイン', 'ピースサインをしている', 'making a peace sign', 'peace sign'],
   ['hd_thumb', '親指を立てる', '親指を立てている', 'giving a thumbs-up', 'thumbs up'], ['hd_hold', '両手で持つ', '両手で物を持っている', 'holding something with both hands', 'holding with both hands']]),
 dict(k='item', t='持ち物・小物', on=P, sec='item', kp='item', opts=[
   ['i_pc', 'ノート PC', 'ノートパソコン', 'a laptop', 'laptop'], ['i_tab', 'タブレット', 'タブレット', 'a tablet', 'tablet'], ['i_phone', 'スマホ', 'スマホ', 'a smartphone', 'smartphone'],
   ['i_cup', 'コーヒー', 'コーヒーカップ', 'a coffee cup', 'coffee cup'], ['i_glass', 'グラス', 'グラス', 'a drinking glass', 'glass'], ['i_book', '本', '本', 'a book', 'book'],
   ['i_doc', '書類', '書類のファイル', 'a document folder', 'documents'], ['i_board', 'クリップボード', 'クリップボード', 'a clipboard', 'clipboard'], ['i_pen', 'ペン', 'ペン', 'a pen', 'pen'],
   ['i_mic', 'マイク', 'マイク', 'a microphone', 'microphone'], ['i_scan', 'バーコードリーダー', 'バーコードリーダー', 'a handheld barcode scanner', 'barcode scanner'], ['i_box', '段ボール箱', '段ボール箱', 'a cardboard box', 'cardboard box'],
   ['i_tool', '工具', '工具', 'hand tools', 'tools'], ['i_helmet', 'ヘルメット（手に）', '手に持ったヘルメット', 'a hard hat held in hand', 'holding helmet'], ['i_camera', 'カメラ', 'カメラ', 'a camera', 'camera'],
   ['i_flower', '花束', '花束', 'a bouquet of flowers', 'bouquet'], ['i_umb', '傘', '傘', 'an umbrella', 'umbrella'], ['i_guitar', 'ギター', 'ギター', 'a guitar', 'guitar']]),
 dict(k='act', t='何をしているか（自由に）', on=P, sec='act', kp='pose', free='例：新人に倉庫の棚を案内している'),
]

IMG += [
 # ---------------- 動物 ----------------
 dict(k='anum', t='数', one=True, on=['ka'], subj=True, opts=[
   ['an1', '1匹', '1匹の', 'one', 'solo'], ['an2', '2匹', '2匹の', 'two', 'two animals'], ['an3', '親子', '親子の', 'a parent and its young', 'mother and baby'], ['anm', '群れ', '群れの', 'a group of', 'herd']]),
 dict(k='ani', t='動物', one=True, on=['ka'], subj=True, opts=[
   ['an_dog', '犬', '犬', 'dog', 'dog'], ['an_cat', '猫', '猫', 'cat', 'cat'], ['an_rab', 'うさぎ', 'うさぎ', 'rabbit', 'rabbit'], ['an_ham', 'ハムスター', 'ハムスター', 'hamster', 'hamster'],
   ['an_bird', '小鳥', '小鳥', 'small songbird', 'small bird'], ['an_parrot', 'インコ', 'インコ', 'parakeet', 'parakeet'], ['an_owl', 'フクロウ', 'フクロウ', 'owl', 'owl'], ['an_peng', 'ペンギン', 'ペンギン', 'penguin', 'penguin'],
   ['an_horse', '馬', '馬', 'horse', 'horse'], ['an_cow', '牛', '牛', 'cow', 'cow'], ['an_sheep', 'ひつじ', 'ひつじ', 'sheep', 'sheep'], ['an_pig', 'ぶた', 'ぶた', 'pig', 'pig'],
   ['an_panda', 'パンダ', 'パンダ', 'giant panda', 'panda'], ['an_bear', 'くま', 'くま', 'bear', 'bear'], ['an_fox', 'きつね', 'きつね', 'fox', 'fox'], ['an_tanuki', 'たぬき', 'たぬき', 'raccoon dog (tanuki)', 'tanuki'],
   ['an_deer', 'しか', 'しか', 'deer', 'deer'], ['an_lion', 'ライオン', 'ライオン', 'lion', 'lion'], ['an_tiger', 'トラ', 'トラ', 'tiger', 'tiger'], ['an_ele', 'ぞう', 'ぞう', 'elephant', 'elephant'],
   ['an_gir', 'キリン', 'キリン', 'giraffe', 'giraffe'], ['an_monkey', 'さる', 'さる', 'monkey', 'monkey'], ['an_dolph', 'イルカ', 'イルカ', 'dolphin', 'dolphin'], ['an_whale', 'クジラ', 'クジラ', 'whale', 'whale'],
   ['an_fish', '魚', '魚', 'fish', 'fish'], ['an_turtle', 'かめ', 'かめ', 'turtle', 'turtle'], ['an_frog', 'カエル', 'カエル', 'frog', 'frog'], ['an_bfly', 'チョウ', 'チョウ', 'butterfly', 'butterfly'],
   ['an_otter', 'カワウソ', 'カワウソ', 'otter', 'otter'], ['an_dino', '恐竜', '恐竜', 'dinosaur', 'dinosaur']]),
 dict(k='dogb', t='犬の種類', one=True, on=['ka'], subj=True, when={'ani': ['an_dog']}, opts=[
   ['db_shiba', '柴犬', '柴犬', 'Shiba Inu', 'shiba inu'], ['db_akita', '秋田犬', '秋田犬', 'Akita', 'akita'], ['db_poodle', 'トイプードル', 'トイプードル', 'toy poodle', 'toy poodle'],
   ['db_chi', 'チワワ', 'チワワ', 'Chihuahua', 'chihuahua'], ['db_dachs', 'ミニチュアダックスフンド', 'ミニチュアダックスフンド', 'miniature dachshund', 'dachshund'], ['db_pom', 'ポメラニアン', 'ポメラニアン', 'Pomeranian', 'pomeranian'],
   ['db_corgi', 'コーギー', 'コーギー', 'corgi', 'corgi'], ['db_golden', 'ゴールデンレトリバー', 'ゴールデンレトリバー', 'golden retriever', 'golden retriever'], ['db_lab', 'ラブラドールレトリバー', 'ラブラドールレトリバー', 'Labrador retriever', 'labrador'],
   ['db_french', 'フレンチブルドッグ', 'フレンチブルドッグ', 'French bulldog', 'french bulldog'], ['db_husky', 'シベリアンハスキー', 'シベリアンハスキー', 'Siberian husky', 'husky'], ['db_border', 'ボーダーコリー', 'ボーダーコリー', 'border collie', 'border collie'],
   ['db_beagle', 'ビーグル', 'ビーグル', 'beagle', 'beagle'], ['db_mix', '雑種', '雑種の犬', 'mixed-breed dog', 'mixed breed dog']]),
 dict(k='catb', t='猫の種類', one=True, on=['ka'], subj=True, when={'ani': ['an_cat']}, opts=[
   ['cb_mike', '三毛猫', '三毛猫', 'calico cat', 'calico cat'], ['cb_cha', '茶トラ', '茶トラの猫', 'orange tabby cat', 'orange tabby'], ['cb_kiji', 'キジトラ', 'キジトラの猫', 'brown tabby cat', 'brown tabby'],
   ['cb_saba', 'サバトラ', 'サバトラの猫', 'silver tabby cat', 'silver tabby'], ['cb_black', '黒猫', '黒猫', 'black cat', 'black cat'], ['cb_white', '白猫', '白猫', 'white cat', 'white cat'],
   ['cb_hachi', 'ハチワレ', 'ハチワレの猫', 'tuxedo cat', 'tuxedo cat'], ['cb_scot', 'スコティッシュフォールド', 'スコティッシュフォールド', 'Scottish Fold', 'scottish fold'], ['cb_ame', 'アメリカンショートヘア', 'アメリカンショートヘア', 'American Shorthair', 'american shorthair'],
   ['cb_russ', 'ロシアンブルー', 'ロシアンブルー', 'Russian Blue', 'russian blue'], ['cb_maine', 'メインクーン', 'メインクーン', 'Maine Coon', 'maine coon'], ['cb_munch', 'マンチカン', 'マンチカン', 'Munchkin cat', 'munchkin cat'],
   ['cb_rag', 'ラグドール', 'ラグドール', 'Ragdoll', 'ragdoll cat'], ['cb_mix', '雑種', '雑種の猫', 'mixed-breed cat', 'mixed breed cat']]),
 dict(k='aage', t='年齢', one=True, on=['ka'], subj=True, opts=[
   ['aa_baby', '赤ちゃん', '赤ちゃんの', 'baby', 'baby animal'], ['aa_young', '若い', '若い', 'young', 'young'], ['aa_adult', '大人', '大人の', 'adult', 'adult'], ['aa_old', '年をとった', '年をとった', 'elderly', 'old']]),
 dict(k='acol', t='毛・体の色', on=['ka'], sec='ani', kp='col', own=True, jp='毛の色は、', jj='と', ep='Coat colors', opts=[
   ['ac_wh', '白', '白', 'white', 'white fur'], ['ac_bk', '黒', '黒', 'black', 'black fur'], ['ac_br', '茶', '茶色', 'brown', 'brown fur'], ['ac_cr', '薄茶（クリーム）', 'クリーム色', 'cream', 'cream fur'],
   ['ac_gy', '灰色', '灰色', 'gray', 'gray fur'], ['ac_gold', '金色', '金色', 'golden', 'golden fur'], ['ac_red', '赤茶', '赤茶色', 'reddish brown', 'reddish fur'],
   ['ac_spot', 'ぶち', 'ぶち模様', 'spotted', 'spotted'], ['ac_stripe', 'しま', 'しま模様', 'striped', 'striped']]),
 dict(k='afur', t='毛・体の質感', one=True, on=['ka'], sec='ani', opts=[
   ['af_fluffy', 'ふわふわ', 'ふわふわの毛並み', 'fluffy fur', 'fluffy fur'], ['af_glossy', 'つやつや', 'つやつやの毛並み', 'glossy coat', 'glossy fur'], ['af_short', '短い毛', '短い毛', 'a short coat', 'short fur'],
   ['af_long', '長い毛', '長い毛', 'a long flowing coat', 'long fur'], ['af_wet', 'ぬれた', 'ぬれた毛', 'wet fur', 'wet fur'], ['af_scale', 'うろこ', 'うろこのある体', 'scaly skin', 'scales'], ['af_feather', '羽毛', 'やわらかな羽毛', 'soft feathers', 'feathers']]),
 dict(k='apose', t='動作', one=True, on=['ka'], subj=True, opts=[
   ['ap_sit', 'すわる', 'すわっている', 'sitting', 'sitting'], ['ap_lie', 'ふせる', 'ふせている', 'lying down', 'lying down'], ['ap_sleep', '眠る', '丸くなって眠っている', 'curled up asleep', 'sleeping'],
   ['ap_walk', '歩く', '歩いている', 'walking', 'walking'], ['ap_run', '走る', '走っている', 'running', 'running'], ['ap_jump', '跳ぶ', '跳びはねている', 'leaping', 'jumping'],
   ['ap_play', '遊ぶ', 'おもちゃで遊んでいる', 'playing with a toy', 'playing'], ['ap_eat', '食べる', 'ごはんを食べている', 'eating', 'eating'], ['ap_tilt', '首をかしげる', '首をかしげている', 'tilting its head', 'head tilt'],
   ['ap_yawn', 'あくび', '大きなあくびをしている', 'yawning widely', 'yawning'], ['ap_str', 'のびをする', 'ぐっとのびをしている', 'stretching', 'stretching'], ['ap_up', '見上げる', '上を見上げている', 'looking up', 'looking up'],
   ['ap_groom', '毛づくろい', '毛づくろいをしている', 'grooming itself', 'grooming'], ['ap_swim', '泳ぐ', '泳いでいる', 'swimming', 'swimming'], ['ap_fly', '飛ぶ', '飛んでいる', 'flying', 'flying'], ['ap_tog', 'じゃれ合う', 'じゃれ合っている', 'playfully wrestling together', 'playing together']]),
 dict(k='aexpr', t='表情・雰囲気', one=True, on=['ka'], sec='ani', opts=[
   ['ae_happy', '楽しそう', '楽しそうな顔つき', 'a happy expression', 'happy'], ['ae_sleepy', '眠そう', '眠そうな顔つき', 'a sleepy expression', 'sleepy'], ['ae_sharp', 'きりっと', 'きりっとした顔つき', 'an alert, noble expression', 'alert'],
   ['ae_curious', '好奇心いっぱい', '好奇心いっぱいの顔つき', 'a curious expression', 'curious'], ['ae_surp', 'おどろいた', 'おどろいた顔つき', 'a surprised expression', 'surprised'],
   ['ae_sweet', '甘えた', '甘えた顔つき', 'an affectionate expression', 'affectionate'], ['ae_proud', '堂々とした', '堂々とした顔つき', 'a proud, dignified expression', 'majestic']]),
 dict(k='anthro', t='人のように', on=['ka'], sec='ani', opts=[
   ['ah_cloth', '服を着る', '小さな服を着ている', 'wearing small clothes', 'wearing clothes'], ['ah_stand', '2本足で立つ', '2本足で立っている', 'standing on two legs', 'standing upright'],
   ['ah_tool', '道具を使う', '人のように道具を使っている', 'using a tool like a person', 'anthropomorphic'], ['ah_hat', '帽子をかぶる', '帽子をかぶっている', 'wearing a hat', 'wearing hat'], ['ah_glass', 'めがねをかける', 'めがねをかけている', 'wearing glasses', 'wearing glasses']]),
 dict(k='awith', t='いっしょに写すもの', on=['ka'], sec='ani', opts=[
   ['aw_owner', '飼い主の手', '飼い主の手がそっと入る', "its owner's hand gently in frame", 'owner hand'], ['aw_friend', '仲間の動物', 'そばに仲間の動物', 'another animal friend nearby', 'animal friend'],
   ['aw_toy', 'おもちゃ', 'そばにおもちゃ', 'a toy nearby', 'toy'], ['aw_bowl', 'ごはんの器', 'そばにごはんの器', 'a food bowl nearby', 'food bowl'], ['aw_basket', 'かご', '小さなかごに入っている', 'sitting in a small basket', 'basket'], ['aw_blanket', '毛布', 'やわらかい毛布の上', 'on a soft blanket', 'blanket']]),

 # ---------------- 乗り物 ----------------
 dict(k='vera', t='時代・デザイン', one=True, on=['kv'], subj=True, opts=[
   ['ve_classic', 'クラシック（1950年代ごろ）', '1950年代ごろのクラシックな', 'classic 1950s-era', 'classic, 1950s'], ['ve_retro', 'レトロ（1980年代ごろ）', '1980年代ごろのレトロな', 'retro 1980s-style', 'retro, 1980s'],
   ['ve_mod', '現代', '現代の', 'modern', 'modern'], ['ve_fut', '未来的', '未来的なデザインの', 'futuristic', 'futuristic'], ['ve_concept', 'コンセプトモデル', 'コンセプトモデルのような', 'concept-design', 'concept vehicle'], ['ve_worn', '古く使いこまれた', '古く使いこまれた', 'old and well-used', 'old, weathered']]),
 dict(k='veh', t='乗り物', one=True, on=['kv'], subj=True, opts=[
   ['vh_sedan', '乗用車（セダン）', 'セダン', 'sedan', 'sedan car'], ['vh_suv', 'SUV', 'SUV', 'SUV', 'suv'], ['vh_sports', 'スポーツカー', 'スポーツカー', 'sports car', 'sports car'],
   ['vh_kei', '軽自動車', '軽自動車', 'Japanese kei car', 'kei car'], ['vh_wagon', 'ワゴン', 'ワゴン車', 'station wagon', 'station wagon'], ['vh_camper', 'キャンピングカー', 'キャンピングカー', 'camper van', 'camper van'],
   ['vh_pickup', 'ピックアップトラック', 'ピックアップトラック', 'pickup truck', 'pickup truck'], ['vh_truck', '大型トラック', '大型トラック', 'large delivery truck', 'truck'], ['vh_bus', '路線バス', '路線バス', 'city bus', 'city bus'],
   ['vh_coach', '観光バス', '観光バス', 'tour coach', 'coach bus'], ['vh_taxi', 'タクシー', 'タクシー', 'taxi', 'taxi'], ['vh_fire', '消防車', '消防車', 'fire engine', 'fire truck'], ['vh_amb', '救急車', '救急車', 'ambulance', 'ambulance'],
   ['vh_exc', 'ショベルカー', 'ショベルカー', 'excavator', 'excavator'], ['vh_fork', 'フォークリフト', 'フォークリフト', 'forklift', 'forklift'], ['vh_train', '電車（通勤電車）', '通勤電車', 'commuter train', 'commuter train'],
   ['vh_hsr', '高速鉄道（新幹線のような）', '新幹線のような高速鉄道', 'high-speed bullet train', 'bullet train'], ['vh_tram', '路面電車', '路面電車', 'streetcar', 'tram'], ['vh_steam', '蒸気機関車', '蒸気機関車', 'steam locomotive', 'steam locomotive'],
   ['vh_plane', '旅客機', '旅客機', 'passenger jet airliner', 'airliner'], ['vh_prop', '小型プロペラ機', '小型プロペラ機', 'small propeller plane', 'propeller plane'], ['vh_heli', 'ヘリコプター', 'ヘリコプター', 'helicopter', 'helicopter'],
   ['vh_cruise', '客船', '大きな客船', 'cruise ship', 'cruise ship'], ['vh_fboat', '漁船', '漁船', 'fishing boat', 'fishing boat'], ['vh_yacht', 'ヨット', 'ヨット', 'sailboat', 'sailboat'],
   ['vh_bike', '自転車', '自転車', 'bicycle', 'bicycle'], ['vh_road', 'ロードバイク', 'ロードバイク', 'road bike', 'road bike'], ['vh_moto', 'バイク', 'バイク', 'motorcycle', 'motorcycle'], ['vh_scoot', 'スクーター', 'スクーター', 'scooter', 'scooter'],
   ['vh_rocket', 'ロケット', 'ロケット', 'rocket', 'rocket'], ['vh_balloon', '熱気球', '熱気球', 'hot air balloon', 'hot air balloon'], ['vh_ship', '宇宙船（空想）', '空想の宇宙船', 'imaginary spaceship', 'spaceship']]),
 dict(k='vcol', t='車体の色', on=['kv'], sec='veh', kp='col', own=True, jp='車体の色は、', jj='と', ep='Body colors', opts=[
   ['vc_wh', '白', '白', 'white', 'white'], ['vc_bk', '黒', '黒', 'black', 'black'], ['vc_sv', '銀', '銀色', 'silver', 'silver'], ['vc_rd', '赤', '赤', 'red', 'red'], ['vc_bl', '青', '青', 'blue', 'blue'],
   ['vc_gr', '緑', '緑', 'green', 'green'], ['vc_yl', '黄', '黄色', 'yellow', 'yellow'], ['vc_or', 'オレンジ', 'オレンジ', 'orange', 'orange'], ['vc_cr', 'クリーム', 'クリーム色', 'cream', 'cream']]),
 dict(k='vfin', t='仕上げ', one=True, on=['kv'], sec='veh', opts=[
   ['vf_gloss', 'つやのある', 'つやのある塗装', 'a glossy paint finish', 'glossy paint'], ['vf_matte', 'マット', 'つや消しのマットな塗装', 'a matte paint finish', 'matte paint'],
   ['vf_metal', 'メタリック', 'メタリックな塗装', 'metallic paint', 'metallic paint'], ['vf_chrome', 'クロームのかがやき', 'クロームの部品がかがやく', 'gleaming chrome details', 'chrome details'], ['vf_rust', 'さびた', 'ところどころさびた車体', 'patches of rust', 'rusty']]),
 dict(k='vstate', t='状態', on=['kv'], sec='veh', opts=[
   ['vs_new', 'ぴかぴか', '新品のようにぴかぴか', 'spotless, like new', 'pristine'], ['vs_mud', '泥はね', '泥がはねている', 'splashed with mud', 'muddy'], ['vs_wet', '雨にぬれた', '雨にぬれている', 'wet with rain', 'wet surface'],
   ['vs_snow', '雪が積もった', '雪が少し積もっている', 'dusted with snow', 'snow covered'], ['vs_light', 'ライトが点く', 'ライトが点いている', 'headlights on', 'headlights on'], ['vs_load', '荷物を積む', '荷物を積んでいる', 'loaded with cargo', 'loaded with cargo']]),
 dict(k='vhmove', t='動き', one=True, on=['kv'], subj=True, opts=[
   ['vm_park', '停まっている', '停まっている', 'parked', 'parked'], ['vm_slow', 'ゆっくり走る', 'ゆっくり走っている', 'moving slowly', 'driving slowly'], ['vm_fast', '速く走る', '速く走り抜けている', 'speeding past', 'speeding'],
   ['vm_curve', 'カーブを曲がる', 'カーブを曲がっている', 'taking a curve', 'cornering'], ['vm_station', '駅に停車中', '駅に停車している', 'stopped at a station platform', 'at station'],
   ['vm_take', '離陸する', '離陸している', 'taking off', 'taking off'], ['vm_land', '着陸する', '着陸しようとしている', 'coming in to land', 'landing'],
   ['vm_harbor', '港に停泊', '港に停泊している', 'moored in a harbor', 'moored in harbor'], ['vm_wave', '波を切って進む', '波を切って進んでいる', 'cutting through the waves', 'sailing through waves']]),
 dict(k='vview', t='見る位置', one=True, on=['kv'], sec='veh', opts=[
   ['vw_front', '正面', '正面から見る', 'seen from the front', 'front view'], ['vw_34', 'ななめ前', 'ななめ前から見る', 'seen from a front three-quarter angle', 'three-quarter front view'],
   ['vw_side', '真横', '真横から見る', 'seen from the side', 'side view'], ['vw_rear', '後ろ', '後ろから見る', 'seen from behind', 'rear view'], ['vw_top', '上から', '上から見る', 'seen from above', 'top view'],
   ['vw_in', '運転席から', '運転席から前を見る', 'seen from the driver’s seat looking out', 'interior, driver view'], ['vw_low', '下から見上げる', '低い位置から見上げる', 'seen from a low angle', 'low angle']]),

 # ---------------- 料理 ----------------
 dict(k='fdish', t='料理・飲み物', one=True, on=['kfood'], subj=True, opts=[
   ['fd_teishoku', '和定食', 'ごはんとみそ汁のついた和定食', 'a Japanese set meal with rice and miso soup', 'japanese set meal'], ['fd_sushi', '寿司', '寿司', 'sushi', 'sushi'],
   ['fd_ramen', 'ラーメン', 'ラーメン', 'a bowl of ramen', 'ramen'], ['fd_soba', 'そば・うどん', 'そば', 'a bowl of soba noodles', 'soba'], ['fd_tempura', '天ぷら', '天ぷら', 'tempura', 'tempura'],
   ['fd_curry', 'カレーライス', 'カレーライス', 'Japanese curry rice', 'curry rice'], ['fd_onigiri', 'おにぎり', 'おにぎり', 'onigiri rice balls', 'onigiri'], ['fd_bento', '弁当', '弁当', 'a bento box lunch', 'bento'],
   ['fd_fish', '焼き魚', '焼き魚', 'grilled fish', 'grilled fish'], ['fd_nabe', '鍋料理', '鍋料理', 'a simmering hot pot', 'hot pot'], ['fd_pasta', 'パスタ', 'パスタ', 'pasta', 'pasta'],
   ['fd_pizza', 'ピザ', 'ピザ', 'pizza', 'pizza'], ['fd_burger', 'ハンバーガー', 'ハンバーガー', 'a burger', 'burger'], ['fd_steak', 'ステーキ', 'ステーキ', 'a steak', 'steak'],
   ['fd_salad', 'サラダ', 'サラダ', 'a fresh salad', 'salad'], ['fd_soup', 'スープ', 'スープ', 'a bowl of soup', 'soup'], ['fd_bread', 'パン', '焼きたてのパン', 'freshly baked bread', 'bread'],
   ['fd_cake', 'ケーキ', 'ケーキ', 'a slice of cake', 'cake'], ['fd_wagashi', '和菓子', '和菓子', 'Japanese wagashi sweets', 'wagashi'], ['fd_parfait', 'パフェ', 'パフェ', 'a parfait', 'parfait'],
   ['fd_fruit', 'フルーツ', '切ったフルーツ', 'cut fresh fruit', 'fruit'], ['fd_coffee', 'コーヒー', 'コーヒー', 'a cup of coffee', 'coffee'], ['fd_tea', 'お茶', '緑茶', 'a cup of green tea', 'green tea'],
   ['fd_juice', 'ジュース', 'ジュース', 'a glass of juice', 'juice'], ['fd_cocktail', 'カクテル', 'カクテル', 'a cocktail', 'cocktail']]),
 dict(k='fplate', t='盛り付け', one=True, on=['kfood'], sec='food', opts=[
   ['fp_simple', 'シンプル', 'シンプルな盛り付け', 'simple plating', 'simple plating'], ['fp_home', '家庭的', '家庭的な盛り付け', 'homestyle plating', 'homestyle'],
   ['fp_fine', 'レストランのよう', 'レストランのような上品な盛り付け', 'refined restaurant plating', 'fine dining plating'], ['fp_rich', '豪華', '豪華な盛り付け', 'lavish plating', 'lavish'],
   ['fp_color', '色とりどり', '色とりどりの盛り付け', 'colorful plating', 'colorful'], ['fp_small', '少しずつ並べる', '少しずつ並べた盛り付け', 'small portions arranged in a row', 'tasting portions']]),
 dict(k='fware', t='器', one=True, on=['kfood'], sec='food', opts=[
   ['fw_white', '白い皿', '白い皿', 'a white plate', 'white plate'], ['fw_wa', '和食器（陶器）', '和食器の陶器', 'Japanese ceramic tableware', 'japanese ceramics'], ['fw_wood', '木の器', '木の器', 'a wooden bowl', 'wooden bowl'],
   ['fw_glass', 'ガラスの器', 'ガラスの器', 'a glass dish', 'glassware'], ['fw_skillet', '鉄板・スキレット', '鉄のスキレット', 'a cast-iron skillet', 'cast iron skillet'],
   ['fw_bento', '弁当箱', '弁当箱', 'a bento box', 'bento box'], ['fw_jubako', '重箱', '重箱', 'a lacquered tiered box', 'jubako'], ['fw_mug', 'マグカップ', 'マグカップ', 'a mug', 'mug'], ['fw_paper', '紙の容器', '持ち帰り用の紙の容器', 'a paper takeout container', 'takeout container']]),
 dict(k='fstate', t='シズル感', on=['kfood'], sec='food', opts=[
   ['fs_steam', '湯気', '湯気が立っている', 'steam rising', 'steam'], ['fs_fresh', '焼きたて', '焼きたて', 'fresh out of the oven', 'freshly baked'], ['fs_gloss', 'つや', 'ソースにつやがある', 'a glossy sauce', 'glossy'],
   ['fs_drop', '冷たい水滴', 'グラスに冷たい水滴', 'cold condensation droplets', 'condensation'], ['fs_melt', 'とろける', 'チーズがとろけている', 'melting cheese', 'melting'],
   ['fs_cut', '断面を見せる', '断面を見せている', 'a cross-section showing the inside', 'cross section'], ['fs_bite', 'ひと口かじった', 'ひと口かじったあと', 'with one bite taken', 'bitten'],
   ['fs_pour', '注いでいる', '注いでいる途中', 'being poured', 'pouring'], ['fs_sauce', 'ソースをかける', 'ソースをかけている途中', 'sauce being drizzled', 'drizzling sauce']]),
 dict(k='fprops', t='まわりのもの', on=['kfood'], sec='food', opts=[
   ['fo_chop', '箸', '箸を添える', 'chopsticks alongside', 'chopsticks'], ['fo_fork', 'ナイフとフォーク', 'ナイフとフォークを添える', 'a knife and fork alongside', 'cutlery'], ['fo_table', '木のテーブル', '木のテーブルの上', 'on a wooden table', 'wooden table'],
   ['fo_marble', '白い大理石', '白い大理石の上', 'on white marble', 'marble surface'], ['fo_cloth', 'リネンのクロス', 'リネンのクロスを敷く', 'with a linen napkin', 'linen cloth'], ['fo_hand', '手が少し入る', '手が少し画面に入る', 'a hand partly in frame', 'hand in frame'],
   ['fo_ing', '材料を散らす', 'まわりに材料を少し散らす', 'a few raw ingredients scattered around', 'ingredients scattered'], ['fo_window', '窓辺', '窓辺に置く', 'by a window', 'by the window']]),

 # ---------------- 物・商品 ----------------
 dict(k='otype', t='物の種類', one=True, on=['kobj'], subj=True, opts=[
   ['ob_bottle', 'スキンケアのボトル', 'スキンケアのボトル', 'a skincare bottle', 'skincare bottle'], ['ob_watch', '腕時計', '腕時計', 'a wristwatch', 'wristwatch'], ['ob_sneaker', 'スニーカー', 'スニーカー', 'a sneaker', 'sneaker'],
   ['ob_bag', 'かばん', '革のかばん', 'a leather bag', 'leather bag'], ['ob_phone', 'スマホ', 'スマホ', 'a smartphone', 'smartphone'], ['ob_pc', 'ノートパソコン', 'ノートパソコン', 'a laptop', 'laptop'],
   ['ob_hp', 'ヘッドホン', 'ヘッドホン', 'headphones', 'headphones'], ['ob_mug', 'マグカップ', 'マグカップ', 'a mug', 'mug'], ['ob_perfume', '香水のびん', '香水のびん', 'a perfume bottle', 'perfume bottle'],
   ['ob_book', '本', '本', 'a book', 'book'], ['ob_chair', 'いす', 'デザインのいす', 'a designer chair', 'chair'], ['ob_lamp', 'ランプ', 'ランプ', 'a lamp', 'lamp'], ['ob_stat', '文房具', '文房具', 'stationery', 'stationery'],
   ['ob_toy', 'おもちゃ', 'おもちゃ', 'a toy', 'toy'], ['ob_tool', '工具', '工具', 'a hand tool', 'tool'], ['ob_part', '機械の部品', '機械の部品', 'a machine part', 'machine part'],
   ['ob_box', '段ボール箱', '段ボール箱', 'a cardboard shipping box', 'cardboard box'], ['ob_drink', 'びん入りの飲み物', 'びん入りの飲み物', 'a bottled drink', 'bottled drink'], ['ob_pack', 'パッケージの箱', '商品のパッケージの箱', 'a product package box', 'product packaging'],
   ['ob_jewel', 'アクセサリー', 'アクセサリー', 'a piece of jewelry', 'jewelry']]),
 dict(k='oplace', t='置き方', one=True, on=['kobj'], sec='obj', opts=[
   ['op_stand', '台の上に置く', '台の上に置く', 'placed on a pedestal', 'on pedestal'], ['op_float', '浮かせる', '宙に浮かせる', 'floating in mid-air', 'floating'], ['op_hand', '手に持つ', '手に持っている', 'held in a hand', 'held in hand'],
   ['op_row', '並べる', 'いくつか並べて置く', 'several arranged in a row', 'arranged in a row'], ['op_open', '開けた状態', 'ふたや箱を開けた状態', 'opened to show the inside', 'opened'], ['op_use', '使っている場面', '使っている場面', 'shown in use', 'in use'],
   ['op_stack', '積み重ねる', '積み重ねる', 'stacked', 'stacked'], ['op_lean', '立てかける', '斜めに立てかける', 'leaning at an angle', 'leaning']]),
 dict(k='obg', t='背景', one=True, on=['kobj'], sec='obj', kp='bgp', opts=[
   ['og_white', '真っ白（切り抜き向け）', '真っ白な背景', 'a pure white seamless background', 'white background'], ['og_paper', '単色のペーパー', '単色のペーパーの背景', 'a solid-color paper backdrop', 'solid color backdrop'],
   ['og_marble', '大理石', '大理石の台', 'a marble surface', 'marble'], ['og_wood', '木の台', '木の台', 'a wooden surface', 'wood surface'], ['og_conc', 'コンクリート', 'コンクリートの台', 'a concrete surface', 'concrete'],
   ['og_cloth', '布', 'しわのある布の上', 'draped fabric', 'fabric backdrop'], ['og_room', '生活の中', '生活感のある部屋の中', 'a lived-in room', 'lifestyle setting'], ['og_nature', '自然の中', '石や葉のある自然の中', 'among natural stones and leaves', 'natural setting']]),
 dict(k='oshadow', t='影と映り込み', one=True, on=['kobj'], sec='obj', opts=[
   ['os_soft', 'やわらかい影', 'やわらかい影を落とす', 'with a soft shadow', 'soft shadow'], ['os_none', '影なし', '影をほとんど落とさない', 'with almost no shadow', 'no shadow'],
   ['os_hard', 'はっきりした影', 'はっきりした影を落とす', 'with a crisp, hard shadow', 'hard shadow'], ['os_refl', '床に映り込む', '台に映り込みがある', 'with a reflection on the surface', 'reflection'], ['os_water', '水面に映る', '水面に映っている', 'reflected in water', 'water reflection']]),
 dict(k='odetail', t='見せたい所', on=['kobj'], sec='obj', opts=[
   ['od_whole', '全体の形', '全体の形がよく分かる', 'the full shape clearly visible', 'full product'], ['od_tex', '質感のアップ', '素材の質感に寄る', 'a close look at the material texture', 'texture detail'],
   ['od_logo', 'ロゴを入れる所を空ける', 'ロゴや文字を後から入れる所を空けておく', 'a clean area left for a logo to be added later', 'blank label area'], ['od_inside', '中身・断面', '中身や断面を見せる', 'the inside or a cross-section', 'cutaway'],
   ['od_scale', '大きさが分かる', '手と一緒に写して大きさが分かる', 'shown with a hand for scale', 'scale reference'], ['od_var', '色ちがいを並べる', '色ちがいを並べる', 'color variations side by side', 'color variants']]),

 # ---------------- 植物 ----------------
 dict(k='plant', t='植物・花', one=True, on=['kpl'], subj=True, opts=[
   ['pl_sakura', '桜', '桜', 'cherry blossoms', 'cherry blossoms'], ['pl_ume', '梅', '梅の花', 'plum blossoms', 'plum blossoms'], ['pl_sun', 'ひまわり', 'ひまわり', 'sunflowers', 'sunflowers'],
   ['pl_rose', 'バラ', 'バラ', 'roses', 'roses'], ['pl_tulip', 'チューリップ', 'チューリップ', 'tulips', 'tulips'], ['pl_hydra', 'あじさい', 'あじさい', 'hydrangeas', 'hydrangeas'],
   ['pl_momiji', '紅葉', '紅葉したもみじ', 'red autumn maple leaves', 'autumn maple'], ['pl_mon', '観葉植物（モンステラ）', 'モンステラの観葉植物', 'a monstera houseplant', 'monstera'], ['pl_cactus', 'サボテン', 'サボテン', 'a cactus', 'cactus'],
   ['pl_bonsai', '盆栽', '盆栽', 'a bonsai tree', 'bonsai'], ['pl_bamboo', '竹', '竹', 'bamboo', 'bamboo'], ['pl_moss', '苔', '苔', 'moss', 'moss'], ['pl_lav', 'ラベンダー', 'ラベンダー', 'lavender', 'lavender'],
   ['pl_nano', '菜の花', '菜の花', 'canola blossoms', 'rapeseed flowers'], ['pl_rice', '稲穂', '実った稲穂', 'ripe rice ears', 'rice ears'], ['pl_asagao', '朝顔', '朝顔', 'morning glories', 'morning glory'],
   ['pl_lotus', '蓮', '蓮の花', 'a lotus flower', 'lotus'], ['pl_tsubaki', '椿', '椿', 'camellias', 'camellia']]),
 dict(k='pstate', t='植物の状態', one=True, on=['kpl'], subj=True, opts=[
   ['ps_bud', 'つぼみ', 'つぼみの', 'in bud', 'flower buds'], ['ps_full', '満開', '満開の', 'in full bloom', 'full bloom'], ['ps_fall', '散りかけ', '花びらが散りかけた', 'with petals falling', 'falling petals'],
   ['ps_dew', '朝露', '朝露にぬれた', 'covered in morning dew', 'morning dew'], ['ps_pot', '鉢植え', '鉢植えの', 'potted', 'potted plant'], ['ps_bouq', '花束', '花束にした', 'arranged in a bouquet', 'bouquet'],
   ['ps_vase', '一輪ざし', '一輪ざしにいけた', 'a single stem in a vase', 'single flower in vase'], ['ps_press', '押し花', '押し花にした', 'pressed and dried', 'pressed flower']]),

 # ---------------- 風景 ----------------
 dict(k='terrain', t='地形・景色', one=True, on=['kland'], subj=True, opts=[
   ['tr_mount', '山', '山々', 'mountains', 'mountains'], ['tr_sea', '海', '広い海', 'the open sea', 'ocean'], ['tr_beach', '砂浜', '砂浜', 'a sandy beach', 'beach'], ['tr_cape', '岬と灯台', '岬に立つ灯台', 'a lighthouse on a cape', 'lighthouse'],
   ['tr_forest', '森', '深い森', 'a deep forest', 'forest'], ['tr_bamboo', '竹林', '竹林', 'a bamboo grove', 'bamboo forest'], ['tr_lake', '湖', '湖', 'a lake', 'lake'], ['tr_river', '川', '川', 'a river', 'river'],
   ['tr_fall', '滝', '滝', 'a waterfall', 'waterfall'], ['tr_gorge', '渓谷', '渓谷', 'a gorge', 'gorge'], ['tr_terrace', '棚田', '棚田', 'terraced rice fields', 'rice terraces'], ['tr_meadow', '草原', '草原', 'a grassy meadow', 'meadow'],
   ['tr_flower', '花畑', '一面の花畑', 'a field of flowers', 'flower field'], ['tr_desert', '砂漠', '砂漠', 'a desert', 'desert'], ['tr_snow', '雪原', '雪原', 'a snowfield', 'snowfield'], ['tr_glacier', '氷河', '氷河', 'a glacier', 'glacier'],
   ['tr_volcano', '火山', '火山', 'a volcano', 'volcano'], ['tr_island', '島', '小さな島', 'a small island', 'island'], ['tr_cloud', '雲海', '山から見る雲海', 'a sea of clouds seen from a peak', 'sea of clouds'], ['tr_country', '田舎の村', '田舎の村', 'a countryside village', 'countryside village']]),
 dict(k='sky', t='空', one=True, on=['kland', 'karch', 'kv', 'kpl', 'kcr'], sec='time', opts=[
   ['sk_blue', '青空', '青空', 'a clear blue sky', 'blue sky'], ['sk_sunset', '夕焼け', '夕焼けの空', 'a sunset sky', 'sunset'], ['sk_sunrise', '朝焼け', '朝焼けの空', 'a sunrise sky', 'sunrise'],
   ['sk_stars', '星空', '満天の星空', 'a starry sky', 'starry sky'], ['sk_milky', '天の川', '天の川', 'the Milky Way', 'milky way'], ['sk_moon', '月夜', '月の明るい夜空', 'a moonlit sky', 'moonlight'],
   ['sk_aurora', 'オーロラ', 'オーロラ', 'the aurora', 'aurora'], ['sk_thunder', '雷雲', '雷雲', 'towering storm clouds', 'storm clouds'], ['sk_rainbow', '虹', '虹', 'a rainbow', 'rainbow']]),

 # ---------------- 建物・室内 ----------------
 dict(k='btype', t='建物・場所', one=True, on=['karch'], subj=True, opts=[
   ['bt_office', 'オフィス', '明るいオフィス', 'a bright modern office', 'modern office'], ['bt_meet', '会議室', 'ガラス張りの会議室', 'a glass-walled meeting room', 'meeting room'],
   ['bt_factory', '工場', '清潔な工場の中', 'a clean factory floor', 'factory interior'], ['bt_ware', '倉庫', '棚が並ぶ倉庫', 'a warehouse with tall shelves', 'warehouse'],
   ['bt_lab', '研究所', '研究所の実験室', 'a research laboratory', 'laboratory'], ['bt_shop', '店', '店の中', 'a retail shop', 'shop interior'], ['bt_cafe', 'カフェ', '木のぬくもりのあるカフェ', 'a cozy wooden cafe', 'cafe'],
   ['bt_rest', 'レストラン', 'レストラン', 'a restaurant', 'restaurant'], ['bt_lobby', 'ホテルのロビー', 'ホテルのロビー', 'a hotel lobby', 'hotel lobby'], ['bt_house', '住宅（外観）', '住宅の外観', 'the exterior of a house', 'house exterior'],
   ['bt_living', 'リビング', 'リビング', 'a living room', 'living room'], ['bt_kitchen', 'キッチン', 'キッチン', 'a kitchen', 'kitchen'], ['bt_wa', '和室', '畳の和室', 'a tatami room', 'tatami room'],
   ['bt_temple', '和風の古い建物', '和風の古い木造の建物', 'a traditional Japanese wooden building', 'traditional japanese architecture'], ['bt_tower', '高層ビル街', '高層ビルの並ぶ街', 'a skyscraper district', 'skyscrapers'],
   ['bt_arcade', '商店街', 'アーケードの商店街', 'a covered shopping street', 'shopping street'], ['bt_station', '駅', '駅のホーム', 'a train station platform', 'train station'], ['bt_airport', '空港', '空港のターミナル', 'an airport terminal', 'airport'],
   ['bt_lib', '図書館', '図書館', 'a library', 'library'], ['bt_museum', '美術館', '美術館', 'an art museum', 'museum'], ['bt_class', '研修室', '研修室', 'a training room', 'classroom'],
   ['bt_town', '古い町並み', '古い町並み', 'a historic old town street', 'old town'], ['bt_future', '未来都市', '未来の都市', 'a futuristic city', 'futuristic city']]),
 dict(k='istyle', t='内装の様式', one=True, on=['karch'], sec='arch', opts=[
   ['is_nordic', '北欧', '北欧風の内装', 'Scandinavian interior design', 'scandinavian interior'], ['is_wamod', '和モダン', '和モダンの内装', 'modern Japanese interior design', 'japanese modern interior'],
   ['is_ind', 'インダストリアル', 'インダストリアルな内装', 'industrial interior design', 'industrial interior'], ['is_min', 'ミニマル', 'ミニマルな内装', 'minimalist interior design', 'minimalist interior'],
   ['is_nat', 'ナチュラル（木）', '木を多く使ったナチュラルな内装', 'natural wood-rich interior', 'natural wood interior'], ['is_lux', 'ラグジュアリー', 'ラグジュアリーな内装', 'luxurious interior design', 'luxury interior'],
   ['is_retro', 'レトロ', 'レトロな内装', 'retro interior design', 'retro interior'], ['is_bot', 'ボタニカル', '植物の多いボタニカルな内装', 'a botanical interior with many plants', 'botanical interior']]),
 dict(k='aview', t='見せ方', one=True, on=['karch'], sec='arch', opts=[
   ['av_whole', '室内の全体', '部屋の全体が分かるように', 'showing the whole room', 'wide interior'], ['av_front', '外観の正面', '建物の正面から', 'the building facade from the front', 'facade'],
   ['av_plan', '上から（間取りのよう）', '真上から見た間取り図のように', 'a top-down floor-plan view', 'top-down floor plan view'], ['av_window', '窓の外も見える', '窓の外の景色も見える', 'with the view outside the windows visible', 'window view'],
   ['av_empty', '人のいない静かな状態', '人のいない静かな状態', 'empty and quiet, with no people', 'empty, no people'], ['av_busy', '人が行き交う', '人が行き交う', 'busy with people passing through', 'busy, people']]),

 # ---------------- 空想 ----------------
 dict(k='crtype', t='種類', one=True, on=['kcr'], subj=True, opts=[
   ['cr_dragon', 'ドラゴン', 'ドラゴン', 'dragon', 'dragon'], ['cr_uni', 'ユニコーン', 'ユニコーン', 'unicorn', 'unicorn'], ['cr_grif', 'グリフォン', 'グリフォン', 'griffin', 'griffin'], ['cr_phx', 'フェニックス', 'フェニックス', 'phoenix', 'phoenix'],
   ['cr_yokai', '小さな妖怪', '小さな妖怪', 'small Japanese yokai spirit', 'yokai'], ['cr_slime', 'スライム', 'スライム', 'slime creature', 'slime'], ['cr_alien', '宇宙人', '宇宙人', 'alien', 'alien'],
   ['cr_spirit', '森の精霊（動物のような）', '動物のような森の精霊', 'animal-like forest spirit', 'forest spirit'], ['cr_fluff', 'ふわふわの空想の生き物', 'ふわふわの空想の生き物', 'fluffy imaginary creature', 'fluffy creature'],
   ['cr_humanoid', '人型ロボット', '人型ロボット', 'humanoid robot', 'humanoid robot'], ['cr_small', '小型ロボット', '小さなロボット', 'small robot', 'small robot'], ['cr_mecha', '巨大ロボット', '巨大ロボット', 'giant mecha', 'mecha'],
   ['cr_animalbot', '動物型ロボット', '動物の形のロボット', 'animal-shaped robot', 'robot animal'], ['cr_golem', 'ゴーレム', '石のゴーレム', 'stone golem', 'golem'], ['cr_kraken', '海の怪物', '大きな海の怪物', 'giant sea monster', 'sea monster']]),
 dict(k='crmood', t='雰囲気', one=True, on=['kcr'], sec='cr', opts=[
   ['cm_cute', 'かわいい', 'かわいい見た目', 'cute', 'cute'], ['cm_cool', 'かっこいい', 'かっこいい見た目', 'cool and heroic', 'cool'], ['cm_myst', '神秘的', '神秘的な見た目', 'mysterious and mystical', 'mystical'],
   ['cm_scary', 'ややこわい', '少しこわい見た目', 'slightly eerie', 'eerie'], ['cm_funny', 'ゆかい', 'ゆかいな見た目', 'funny and playful', 'whimsical'], ['cm_gentle', 'やさしい', 'やさしい顔つき', 'gentle', 'gentle']]),
 dict(k='crtex', t='体の質感', on=['kcr'], sec='cr', opts=[
   ['ct_scale', 'うろこ', 'うろこにおおわれた体', 'scales', 'scales'], ['ct_feather', '羽毛', '羽毛におおわれた体', 'feathers', 'feathers'], ['ct_fur', 'ふわふわの毛', 'ふわふわの毛におおわれた体', 'fluffy fur', 'fur'], ['ct_metal', '金属', '金属の体', 'metal plating', 'metal'],
   ['ct_glow', '光る模様', '体に光る模様', 'glowing markings', 'glowing patterns'], ['ct_clear', '半透明', '半透明の体', 'a translucent body', 'translucent'], ['ct_stone', '石', '石の体', 'a stone body', 'stone'], ['ct_wood', '木', '木の体', 'a wooden body', 'wood']]),
 dict(k='crsize', t='大きさ', one=True, on=['kcr'], sec='cr', opts=[
   ['cs_palm', '手のひらサイズ', '手のひらにのるくらいの大きさ', 'small enough to sit in a palm', 'tiny'], ['cs_human', '人と同じくらい', '人と同じくらいの大きさ', 'about human-sized', 'human-sized'], ['cs_giant', '建物より大きい', '建物より大きい', 'larger than a building', 'gigantic']]),

 # ---------------- 図解 ----------------
 dict(k='dtype', t='図の種類', one=True, on=['kdiag'], subj=True, opts=[
   ['dt_flow', '手順の流れ（フロー）', '手順の流れを示すフロー図', 'a step-by-step flow diagram', 'flowchart'], ['dt_cmp', '比べる図', '2つを比べる図', 'a side-by-side comparison diagram', 'comparison chart'],
   ['dt_tree', '階層・組織の図', '階層を示す図', 'a hierarchy diagram', 'hierarchy diagram'], ['dt_cycle', 'サイクル（くり返し）', 'くり返しを示すサイクル図', 'a cycle diagram', 'cycle diagram'],
   ['dt_one', '1枚で説明するイラスト', '1枚で説明するイラスト', 'a single explanatory illustration', 'explainer illustration'], ['dt_icons', 'アイコンのセット', '同じ調子のアイコンのセット', 'a consistent set of icons', 'icon set'],
   ['dt_picto', 'ピクトグラム', 'ピクトグラム', 'a pictogram', 'pictogram'], ['dt_map', '地図風', '地図のような図', 'a map-style diagram', 'map style'], ['dt_time', 'タイムライン', '時間の流れを示すタイムライン', 'a timeline', 'timeline'],
   ['dt_iso', '立体の図（アイソメトリック）', 'アイソメトリックの立体の図', 'an isometric diagram', 'isometric diagram']]),
 dict(k='dcol', t='色の数', one=True, on=['kdiag'], sec='diag', opts=[
   ['dc_1', '1色', '1色だけで', 'using a single color', 'monochrome'], ['dc_2', '2色', '2色で', 'using two colors', 'two colors'], ['dc_3', '3色', '3色で', 'using three colors', 'three colors'],
   ['dc_brand', '決めた色（自由欄に書く）', '指定した色で（色は付け足しの欄に書く）', 'using the specified brand colors (listed in the notes)', 'brand colors'], ['dc_full', 'フルカラー', 'フルカラーで', 'in full color', 'full color']]),
 dict(k='dline', t='線と形', one=True, on=['kdiag'], sec='diag', opts=[
   ['dl_thin', '細い線', '細い線で', 'with thin lines', 'thin lines'], ['dl_thick', '太い線', '太い線で', 'with bold lines', 'bold lines'], ['dl_hand', '手書き風', '手書き風の線で', 'with hand-drawn lines', 'hand-drawn'],
   ['dl_round', '角の丸い形', '角の丸い形で', 'with rounded shapes', 'rounded shapes'], ['dl_3d', '影つきの立体', '影をつけて少し立体的に', 'with soft shadows for a slightly 3D look', 'soft shadows']]),
 dict(k='dtext', t='図の中の文字', one=True, on=['kdiag'], sec='diag', opts=[
   ['dx_none', '文字なし（あとで入れる）', '文字は入れず、あとで入れる所を空けておく', 'no text, leaving space for labels to be added later', 'no text'],
   ['dx_head', '見出しだけ', '見出しだけ入れる', 'only a title', 'title only'], ['dx_label', '短いラベル', '短いラベルを入れる', 'short labels', 'short labels']]),
]

IMG += [
 # ---------------- 場所と光 ----------------
 dict(k='bg', t='背景・場所', one=True, on=ALL_BG, subj=True, kp='bgp', opts=[
   ['b_office', 'オフィス', '明るいオフィス', 'a bright modern office', 'modern office'], ['b_meet', '会議室', 'ガラス張りの会議室', 'a glass-walled meeting room', 'meeting room'],
   ['b_class', '研修室', '研修室', 'a training room', 'training room'], ['b_factory', '工場', '清潔な工場の中', 'a clean factory floor', 'factory'], ['b_ware', '倉庫', '棚が並ぶ倉庫', 'a warehouse with tall shelves', 'warehouse'],
   ['b_lab', '研究室', '研究室', 'a laboratory', 'laboratory'], ['b_shop', '店の中', '店の中', 'inside a shop', 'shop'], ['b_cafe', 'カフェ', '木のぬくもりのあるカフェ', 'a cozy wooden cafe', 'cafe'],
   ['b_home', '家のリビング', '家のリビング', 'a home living room', 'living room'], ['b_kitchen', 'キッチン', 'キッチン', 'a kitchen', 'kitchen'], ['b_hosp', '病院', '病院の待合室', 'a hospital waiting area', 'hospital'],
   ['b_lib', '図書館', '図書館', 'a library', 'library'], ['b_gym', 'ジム', 'ジム', 'a gym', 'gym'], ['b_stage', 'ステージ', '講演のステージ', 'a conference stage', 'stage'],
   ['b_station', '駅', '駅のホーム', 'a train station platform', 'train station'], ['b_airport', '空港', '空港', 'an airport', 'airport'], ['b_city', '街', '都会の通り', 'a city street', 'city street'],
   ['b_road', '道路', '広い道路', 'an open road', 'road'], ['b_country', '田舎道', '田舎道', 'a country road', 'country road'], ['b_park', '公園', '緑の多い公園', 'a green park', 'park'],
   ['b_forest', '森', '森の中', 'a forest', 'forest'], ['b_sea', '海辺', '海辺', 'a seaside', 'seaside'], ['b_mount', '山', '山の景色', 'a mountain landscape', 'mountains'], ['b_snow', '雪景色', '雪景色', 'a snowy landscape', 'snowy landscape'],
   ['b_garden', '和風の庭', '和風の庭', 'a Japanese garden', 'japanese garden'], ['b_night', '夜景の見える窓辺', '夜景の見える窓辺', 'by a window overlooking a night city view', 'night city view'],
   ['b_space', '宇宙', '宇宙', 'outer space', 'outer space'], ['b_fantasy', '空想の世界', '空想の世界', 'a fantasy world', 'fantasy world'],
   ['b_studio', '白いスタジオ', '白いスタジオの背景', 'a plain white studio background', 'white background, studio'], ['b_plain', '単色の背景', '淡い単色の背景', 'a soft solid-color background', 'simple background'],
   ['b_grad', 'グラデーションの背景', 'やわらかなグラデーションの背景', 'a soft gradient background', 'gradient background'], ['b_bokeh', 'ぼけた光の背景', 'ぼけた光の粒の背景', 'a background of soft bokeh lights', 'bokeh background']]),
 dict(k='season', t='季節', one=True, sec='time', opts=[
   ['se_spr', '春', '春、桜が咲くころ', 'in spring, with cherry blossoms', 'spring, cherry blossoms'], ['se_esu', '初夏', '初夏、新緑のころ', 'in early summer, with fresh green leaves', 'early summer, fresh greenery'],
   ['se_sum', '夏', '夏の強い日ざしのなか', 'in summer, under strong sunlight', 'summer, strong sunlight'], ['se_rain', '梅雨', '梅雨のしっとりした空気のなか', 'in the rainy season, with damp air', 'rainy season'],
   ['se_aut', '秋', '秋、紅葉のころ', 'in autumn, with red and yellow leaves', 'autumn leaves'], ['se_win', '冬', '冬の冷たい空気のなか', 'in winter, with crisp cold air', 'winter']]),
 dict(k='time', t='時間', one=True, sec='time', opts=[
   ['t_dawn', '夜明け', '夜明け', 'at dawn', 'dawn'], ['t_morn', '朝', '朝', 'in the morning', 'morning'], ['t_noon', '昼', '昼', 'at midday', 'daytime'], ['t_after', '午後', '午後', 'in the afternoon', 'afternoon'],
   ['t_gold', '夕方（ゴールデンアワー）', '夕方のゴールデンアワー', 'during golden hour', 'golden hour'], ['t_blue', '日没後（ブルーアワー）', '日没後のブルーアワー', 'during blue hour after sunset', 'blue hour'],
   ['t_night', '夜', '夜', 'at night', 'night'], ['t_mid', '真夜中', '真夜中', 'in the middle of the night', 'midnight']]),
 dict(k='weather', t='天気', one=True, sec='time', opts=[
   ['we_clear', '晴れ', '晴れ', 'on a clear day', 'clear sky'], ['we_cloud', 'くもり', 'くもり', 'on an overcast day', 'overcast'], ['we_rain', '雨', '雨', 'in the rain', 'rain'],
   ['we_after', '雨上がり', '雨上がりでぬれた地面', 'just after rain, with wet ground', 'wet ground, after rain'], ['we_snow', '雪', '雪が降る', 'in falling snow', 'snowfall'],
   ['we_fog', '霧', '霧が立ちこめる', 'in thick fog', 'fog'], ['we_wind', '風が強い', '風が強い', 'on a windy day', 'windy'], ['we_storm', '嵐', '嵐', 'in a storm', 'storm']]),
 dict(k='light', t='光', one=True, sec='light', opts=[
   ['l_soft', 'やわらかい自然光', 'やわらかい自然光', 'soft natural light', 'soft natural lighting'], ['l_win', '窓からの光', '窓から入る光', 'light coming through a window', 'window light'],
   ['l_cloudy', 'くもりの日の均一な光', 'くもりの日のような均一な光', 'even, diffused overcast light', 'diffused light'], ['l_shade', '日かげの光', '日かげのやわらかい光', 'soft open-shade light', 'open shade'],
   ['l_hard', '真昼の強い光', '真昼の強い日ざし', 'harsh midday sunlight', 'harsh sunlight'], ['l_studio', 'スタジオの3点の光', 'スタジオの3点照明', 'three-point studio lighting', 'studio lighting'],
   ['l_back', '逆光', '逆光で輪郭が光る', 'backlighting with a glowing rim', 'backlit, rim light'], ['l_spot', 'スポットライト', 'スポットライト', 'a single spotlight', 'spotlight'],
   ['l_ring', 'リングライト', 'リングライトの正面からの光', 'frontal ring-light illumination', 'ring light'], ['l_flash', 'フラッシュ', 'カメラのフラッシュを直接当てた光', 'direct on-camera flash', 'direct flash'],
   ['l_warm', '暖かい電球', '暖かい電球の光', 'warm tungsten light', 'warm tungsten light'], ['l_candle', 'ろうそく', 'ろうそくの光', 'candlelight', 'candlelight'], ['l_screen', '画面の光', 'パソコンの画面の光', 'the glow of a computer screen', 'screen glow'],
   ['l_neon', 'ネオン', 'ネオンの光', 'neon lighting', 'neon lights'], ['l_mix', '暖色と寒色をまぜる', '暖かい光と青い光をまぜた光', 'a mix of warm and cool light', 'mixed lighting'],
   ['l_drama', '明暗が強い', '明暗の強いドラマチックな光', 'dramatic high-contrast lighting', 'dramatic lighting']]),
 dict(k='ldir', t='光の向き', one=True, sec='light', opts=[
   ['ld_front', '正面から', '正面から当たる光', 'light from the front', 'front lighting'], ['ld_45', 'ななめ前から（45度）', 'ななめ前から当たる光', 'light from 45 degrees in front', 'rembrandt lighting'],
   ['ld_left', '左から', '左から当たる光', 'light from the left', 'light from left'], ['ld_right', '右から', '右から当たる光', 'light from the right', 'light from right'],
   ['ld_side', '真横から', '真横から当たる光', 'hard side light', 'side lighting'], ['ld_back', '後ろから', '後ろから当たる光', 'light from behind', 'backlighting'],
   ['ld_top', '上から', '上から当たる光', 'light from above', 'top lighting'], ['ld_low', '下から', '下から当たる光', 'light from below', 'under lighting']]),
 dict(k='lnote', t='光のメモ（自由に）', sec='light', free='例：顔の左半分に影を落とす'),

 # ---------------- カメラ ----------------
 dict(k='shot', t='構図（写る範囲）', one=True, sec='cam', opts=[
   ['c_detail', '部分のアップ', '構図は目元など部分のアップ', 'an extreme close-up on a detail', 'extreme close-up'], ['c_close', '顔のアップ', '構図は顔のアップ', 'a close-up of the face', 'close-up'],
   ['c_bust', '胸から上', '構図は胸から上', 'a chest-up shot', 'upper body'], ['c_waist', '腰から上', '構図は腰から上', 'a waist-up shot', 'cowboy shot'], ['c_knee', 'ひざから上', '構図はひざから上', 'a knee-up shot', 'knee up'],
   ['c_full', '全身', '構図は全身', 'a full-body shot', 'full body'], ['c_wide', '引き（人は小さく）', '構図は引きで、人は小さく', 'a wide shot with the subject small in frame', 'wide shot']]),
 dict(k='pos', t='画面のどこに置くか', one=True, sec='cam', opts=[
   ['ps_c', '中央', '主題を画面の中央に置く', 'the subject centered in the frame', 'centered composition'], ['ps_l', '左寄り（三分割）', '主題を画面の左3分の1に置く', 'the subject on the left third of the frame', 'rule of thirds, subject on the left'],
   ['ps_r', '右寄り（三分割）', '主題を画面の右3分の1に置く', 'the subject on the right third of the frame', 'rule of thirds, subject on the right'], ['ps_top', '上に余白', '上に文字を入れる余白を空ける', 'empty space at the top for text', 'copy space at top'],
   ['ps_side', '横に余白', '横に文字を入れる余白を空ける', 'empty space on one side for text', 'copy space on the side'], ['ps_neg', '余白を大きく', '余白を大きくとったミニマルな構図', 'a minimalist composition with generous negative space', 'negative space'],
   ['ps_sym', '左右対称', '左右対称の構図', 'a symmetrical composition', 'symmetrical composition'], ['ps_diag', '対角線', '対角線を使った構図', 'a diagonal composition', 'diagonal composition'],
   ['ps_frame', '手前の物で囲む', '手前の物で額縁のように囲む', 'framed by foreground elements', 'frame within a frame'], ['ps_lead', '道や線で奥へ導く', '道や線で視線を奥へ導く', 'leading lines drawing the eye into the scene', 'leading lines']]),
 dict(k='angle', t='カメラの角度', one=True, sec='cam', opts=[
   ['v_eye', '目の高さ', 'カメラは目の高さから', 'from eye level', 'eye level'], ['v_low', '下から（あおり）', 'カメラは低い位置から見上げる', 'from a low angle looking up', 'low angle'],
   ['v_high', '上から', 'カメラは少し上から見下ろす', 'from a slightly high angle', 'high angle'], ['v_top', '真上から', 'カメラは真上から', 'from directly overhead', 'top-down view'],
   ['v_side', '横から', 'カメラは横から', 'from the side', 'side view'], ['v_ground', '地面すれすれ', 'カメラは地面すれすれから', 'from ground level', 'ground level shot'],
   ['v_ots', '肩ごし', 'カメラは人物の肩ごしから', 'over the shoulder', 'over the shoulder'], ['v_pov', '本人の目線（主観）', '本人の目線から見た主観の構図', 'a first-person point of view', 'pov'],
   ['v_dutch', 'ななめに傾ける', 'カメラをななめに傾ける', 'with a tilted Dutch angle', 'dutch angle']]),
 dict(k='lens', t='レンズ', one=True, sec='cam', opts=[
   ['z_14', '超広角（14mm）', '14mm の超広角レンズで撮る', 'shot on a 14mm ultra-wide lens', '14mm, ultra wide'], ['z_24', '広角（24mm）', '24mm の広角レンズで撮る', 'shot on a 24mm wide-angle lens', '24mm, wide angle'],
   ['z_35', '35mm', '35mm のレンズで撮る', 'shot on a 35mm lens', '35mm'], ['z_50', '50mm', '50mm のレンズで撮る', 'shot on a 50mm lens', '50mm'],
   ['z_85', 'ポートレート（85mm）', '85mm のポートレートレンズで撮る', 'shot on an 85mm portrait lens', '85mm, portrait'], ['z_135', '135mm', '135mm の中望遠レンズで撮る', 'shot on a 135mm lens', '135mm'],
   ['z_200', '望遠（200mm）', '200mm の望遠レンズで撮る', 'shot on a 200mm telephoto lens', 'telephoto'], ['z_macro', 'マクロ', 'マクロレンズで細部まで撮る', 'shot with a macro lens', 'macro'],
   ['z_fish', '魚眼', '魚眼レンズで撮る', 'shot with a fisheye lens', 'fisheye'], ['z_tilt', 'ミニチュア風（チルトシフト）', 'チルトシフトでミニチュアのように撮る', 'shot with a tilt-shift lens for a miniature look', 'tilt-shift']]),
 dict(k='dof', t='ピント', one=True, sec='cam', opts=[
   ['d_f14', 'とても浅い（f/1.4）', '背景を大きくぼかす（f/1.4 くらい）', 'a very shallow depth of field, around f/1.4', 'f/1.4, strong bokeh'], ['d_bokeh', '背景をぼかす', '背景はやわらかくぼかす', 'a softly blurred background', 'bokeh, shallow depth of field'],
   ['d_f8', 'ほどよく（f/8）', '手前から奥までほどよくピントを合わせる（f/8 くらい）', 'a moderate depth of field, around f/8', 'f/8'], ['d_deep', '全体にピント', '全体にピントを合わせる', 'everything in sharp focus', 'deep focus']]),
 dict(k='cam', t='カメラ・撮り方', one=True, sec='cam', opts=[
   ['cm_ff', '一眼カメラ（フルサイズ）', 'フルサイズの一眼カメラで撮ったような写り', 'the look of a full-frame camera', 'full frame camera'], ['cm_mid', '中判カメラ', '中判カメラで撮ったような写り', 'the look of a medium-format camera', 'medium format'],
   ['cm_film', '35mm フィルム', '35mm フィルムで撮ったような写り', 'the look of 35mm film', '35mm film'], ['cm_inst', 'インスタントカメラ', 'インスタントカメラで撮ったような写り', 'the look of an instant camera', 'instant camera'],
   ['cm_phone', 'スマホ', 'スマホで撮ったような写り', 'the look of a smartphone camera', 'smartphone photo'], ['cm_disp', '使い捨てカメラ', '使い捨てカメラで撮ったような写り', 'the look of a disposable film camera', 'disposable camera'],
   ['cm_drone', 'ドローン', 'ドローンで撮ったような写り', 'the look of a drone camera', 'drone shot'], ['cm_cine', 'シネマカメラ', '映画用のシネマカメラで撮ったような写り', 'the look of a digital cinema camera', 'cinema camera']]),
 dict(k='motion', t='動きの写し方', one=True, sec='cam', opts=[
   ['mo_freeze', '動きを止める', '高速シャッターで動きを止める', 'motion frozen with a fast shutter', 'fast shutter, frozen motion'], ['mo_blur', '動きをぶらす', '動いている所を少しぶらす', 'a little motion blur on moving parts', 'motion blur'],
   ['mo_pan', '流し撮り', '流し撮りで背景を流す', 'a panning shot with a streaked background', 'panning shot'], ['mo_long', '長時間露光', '長時間露光で光の線を描く', 'a long exposure with light trails', 'long exposure, light trails']]),

 # ---------------- 色と仕上げ ----------------
 dict(k='tone', t='色調', one=True, sec='color', kp='color', opts=[
   ['o_nat', '自然な色', '自然な色合い', 'natural colors', 'natural colors'], ['o_warm', 'あたたかい', 'あたたかみのある色', 'warm tones', 'warm tones'], ['o_cool', 'すずしい', 'すずしげな青みの色', 'cool bluish tones', 'cool tones'],
   ['o_pastel', 'パステル', 'やさしいパステルカラー', 'soft pastel colors', 'pastel colors'], ['o_muted', 'くすんだ色', 'くすんだ落ち着いた色', 'muted, desaturated colors', 'muted colors'],
   ['o_film', 'フィルムのような色', 'フィルムのような色', 'film-like color grading', 'film color grading'], ['o_teal', '青緑とオレンジ（映画風）', '青緑とオレンジの映画のような色', 'teal-and-orange cinematic grading', 'teal and orange'],
   ['o_sepia', 'セピア', 'セピア色', 'sepia tones', 'sepia'], ['o_mono', 'モノクロ', 'モノクロ', 'black and white', 'monochrome'], ['o_high', '明るく白っぽい（ハイキー）', '明るく白っぽいハイキー', 'a bright high-key look', 'high key'],
   ['o_low', '暗く重い（ローキー）', '暗く重いローキー', 'a dark low-key look', 'low key'], ['o_vivid', '鮮やか', '鮮やかな色', 'vivid saturated colors', 'vivid colors']]),
 dict(k='mood', t='雰囲気', sec='color', opts=[
   ['m_bright', '明るい', '明るい雰囲気', 'a bright mood', 'cheerful'], ['m_calm', '落ち着いた', '落ち着いた雰囲気', 'a calm mood', 'calm'], ['m_pro', 'プロらしい', '信頼感のある雰囲気', 'a professional, trustworthy mood', 'professional'],
   ['m_clean', '清潔感', '清潔感のある雰囲気', 'a clean, fresh mood', 'clean'], ['m_warm', 'あたたかい', 'あたたかい雰囲気', 'a warm, friendly mood', 'warm atmosphere'], ['m_energy', '元気', '元気な雰囲気', 'an energetic mood', 'energetic'],
   ['m_lux', '高級感', '高級感のある雰囲気', 'a luxurious mood', 'luxurious'], ['m_fun', '楽しい', '楽しげな雰囲気', 'a playful mood', 'playful'], ['m_future', '未来的', '未来的な雰囲気', 'a futuristic mood', 'futuristic'],
   ['m_retro', 'なつかしい', 'なつかしい雰囲気', 'a nostalgic mood', 'nostalgic'], ['m_myst', '神秘的', '神秘的な雰囲気', 'a mysterious mood', 'mysterious'], ['m_cool', 'クール', 'クールな雰囲気', 'a cool, sleek mood', 'sleek'],
   ['m_lonely', 'さびしげ', 'さびしげな雰囲気', 'a lonely, quiet mood', 'melancholic'], ['m_tense', '緊張感', '緊張感のある雰囲気', 'a tense mood', 'tense']]),
 dict(k='mat', t='素材・質感', sec='mat', opts=[
   ['mt_wood', '木', '木の質感', 'wood texture', 'wood texture'], ['mt_metal', '金属', '金属の質感', 'metal texture', 'metallic texture'], ['mt_glass', 'ガラス', 'ガラスの透明感', 'clear glass', 'glass'],
   ['mt_cer', '陶器', '陶器の質感', 'ceramic texture', 'ceramic'], ['mt_linen', '布（リネン）', 'リネンの布の質感', 'linen fabric texture', 'linen fabric'], ['mt_knit', 'ニット', 'ニットの編み目', 'knit texture', 'knit texture'],
   ['mt_leather', '革', '革の質感', 'leather texture', 'leather'], ['mt_paper', '紙', '紙の質感', 'paper texture', 'paper texture'], ['mt_stone', '石', '石の質感', 'stone texture', 'stone texture'],
   ['mt_plastic', 'プラスチック', 'つやのあるプラスチック', 'glossy plastic', 'plastic'], ['mt_water', '水・しずく', '水やしずくの透明感', 'water droplets', 'water droplets']]),
 dict(k='sheet', t='設定画（同じ人物・物をそろえる）', one=True, rnd=False, on=P + ['ka', 'kcr', 'kobj', 'kv'], sec='sheet', own=True, opts=[
   ['sh_turn', '向きの設定画', '同じ人物（物）を、正面・横・後ろから見た3つの姿で、1枚に並べた設定画にする', 'a turnaround reference sheet showing the same subject from the front, side and back, side by side on one image', 'turnaround sheet, front view, side view, back view'],
   ['sh_expr', '表情の設定画', '同じ人物の4つの表情（笑顔・まじめ・おどろき・考えている）を、1枚に並べた設定画にする', 'an expression sheet showing the same person with four expressions (smiling, serious, surprised, thinking) on one image', 'expression sheet'],
   ['sh_outfit', '服の設定画', '同じ人物が3つのちがう服を着た姿を、1枚に並べた設定画にする', 'an outfit sheet showing the same person in three different outfits side by side', 'outfit variations sheet'],
   ['sh_pose', 'ポーズの設定画', '同じ人物（物）の4つのちがうポーズを、1枚に並べた設定画にする', 'a pose sheet showing the same subject in four different poses on one image', 'pose sheet']]),
 dict(k='text', t='画像に入れる文字（入れないなら空のまま）', sec='-', free='例：新入社員研修 2027'),
 dict(k='font', t='文字の書体', one=True, sec='-', opts=[
   ['ft_goth', 'ゴシック体', '太いゴシック体', 'a bold sans-serif typeface', 'bold sans-serif text'], ['ft_round', '丸ゴシック', 'やわらかい丸ゴシック', 'a soft rounded sans-serif typeface', 'rounded font'],
   ['ft_min', '明朝体', '上品な明朝体', 'an elegant serif typeface', 'serif text'], ['ft_brush', '筆文字', '力強い筆文字', 'bold brush calligraphy', 'brush calligraphy'], ['ft_hand', '手書き風', '手書き風の文字', 'a hand-lettered style', 'hand-lettering']]),

 # ---------------- 画質・AI っぽさ ----------------
 dict(k='qual', t='画質', rnd=False, sec='qual', note='「8K」「超高精細」のような言葉より、カメラ・レンズ・光の言葉のほうが写実に効きやすい、と OpenAI の資料にあります。', opts=[
   ['q_detail', '細部までくっきり', '細部までくっきりと描く', 'crisp fine detail', 'highly detailed'], ['q_sharp', '自然なシャープさ', 'シャープさは自然に（強くしすぎない）', 'natural sharpness without over-sharpening', 'sharp focus||oversharpened'],
   ['q_noise', 'ノイズが少ない', 'ノイズは少なく', 'clean, low-noise image', 'clean image||noise, grainy'], ['q_grad', 'なめらかな階調', '空や影の色の移り変わりをなめらかに', 'smooth tonal gradations without banding', 'smooth gradients||banding'],
   ['q_hdr', '白とび・黒つぶれが少ない', '明るい所も暗い所も、白とびや黒つぶれをおさえる', 'well-exposed highlights and shadows', 'balanced exposure||overexposed, underexposed'],
   ['q_grain', '細かいフィルムの粒子', '細かいフィルムの粒子を少しだけ', 'a subtle fine film grain', 'subtle film grain'], ['q_color', '正確な色', '物の色は実物どおりに正確に', 'accurate, true-to-life colors', 'accurate colors'],
   ['q_line', '線がきれい（イラスト）', '線はぶれずにきれいに', 'clean, confident linework', 'clean lineart||messy lines']]),
 dict(k='real', t='AI っぽさを消す', rnd=False, sec='real', note='OpenAI の資料（肌の質感・使いこまれた素材・美化しない・修正しすぎない）をもとにしています。ほかは、よく使われる工夫です。', opts=[
   ['re_skin', '肌は修正しすぎない', '肌は修正しすぎず、毛穴やうぶ毛まで自然に', 'real skin texture with visible pores and fine hairs, no heavy retouching', 'detailed skin texture, skin pores||plastic skin, airbrushed, overly smooth skin'],
   ['re_glam', '美化しすぎない', '美化しすぎず、ありのままの見た目に', 'no glamorization; an honest, unidealized look', 'candid, unretouched||glamour, beauty filter'],
   ['re_asym', '自然な左右差', '顔や体は、少しだけ左右がちがう自然な形に', 'a slight natural asymmetry instead of perfect symmetry', 'natural asymmetry||perfectly symmetrical face'],
   ['re_hand', '手と指を自然に', '手と指は、自然な形と本数に', 'natural hands with correctly formed fingers', 'natural hands||extra fingers, fused fingers, deformed hands'],
   ['re_eye', '目を自然に', '目には自然な光の映り込みを入れ、両目の視線をそろえる', 'natural catchlights in the eyes, with both eyes looking the same way', 'catchlights||mismatched eyes'],
   ['re_hair', '髪の毛を自然に', '髪は1本1本の流れと、少しのおくれ毛まで自然に', 'natural hair strands with a few loose flyaway hairs', 'individual hair strands||plastic hair'],
   ['re_light', '光と影をそろえる', '光と影の向きを1つの光源にそろえ、自然な影を落とす', 'consistent lighting from one believable light source, with natural shadows', 'consistent lighting, natural shadows||inconsistent lighting'],
   ['re_sat', '色を盛りすぎない', '彩度とコントラストを上げすぎない', 'restrained saturation and contrast, no over-processed HDR look', 'natural color grading||oversaturated, hdr, overprocessed'],
   ['re_wear', '使いこまれた跡', '服や物に、使いこまれた跡や小さなしわを少し入れる', 'worn materials with slight creases and small imperfections', 'worn materials, fabric wrinkles||pristine cgi surfaces'],
   ['re_life', '生活感', '背景に生活感と小さな乱れを少し入れる', 'a lived-in setting with small, believable imperfections', 'lived-in environment||sterile background'],
   ['re_bg', '背景をくずさない', '背景の物や看板は形をくずさず、文字は読めないほどぼかす', 'coherent background objects, with any signs softly out of focus', 'coherent background||garbled text, warped background'],
   ['re_scale', '大きさと比率を現実どおりに', '物の大きさと比率を現実どおりに', 'real-world scale and proportions for every object', 'correct proportions||distorted proportions'],
   ['re_cg', 'つるつるの CG 感を消す', 'プラスチックのようなつるつるの質感をさけ、素材の質感を正しく', 'accurate material textures instead of a glossy plastic CG look', 'realistic textures||plastic look, waxy, glossy cgi'],
   ['re_cam', '本物のカメラで撮ったように', '本物のカメラで撮ったように、レンズのくせと細かな粒子を少し', 'as if shot on a real camera, with subtle lens character and fine grain', 'shot on a real camera, subtle film grain||cgi, 3d render, digital art'],
   ['re_phone', '加工なしのスマホ写真のように', '加工していないスマホの写真のように、自然な露出で', 'like an unedited smartphone photo with natural exposure', 'unedited smartphone photo||heavy editing']]),
 dict(k='avoid', t='入れたくないもの', rnd=False, sec='avoid', opts=[
   ['v_text', '文字・ロゴ', '文字やロゴのない、すっきりした画面にする', 'no text or logos', 'text, logo, watermark'], ['v_wm', '透かし・サイン', '透かしやサインは入れない', 'no watermark or signature', 'watermark, signature'],
   ['v_extra', '人の数が増える', '人数は指定どおりにする', 'exactly the requested number of people', 'extra people, duplicate'], ['v_limb', '腕や脚が多い', '腕と脚は正しい本数にする', 'the correct number of arms and legs', 'extra limbs'],
   ['v_dist', '顔のゆがみ', '顔立ちは自然で整った形にする', 'natural, well-proportioned facial features', 'distorted face'], ['v_crop', '頭や手足が切れる', '頭や手足が画面の端で切れないようにする', 'the head and limbs fully inside the frame', 'cropped head, out of frame'],
   ['v_dup', '同じ物のくり返し', '同じ物がくり返し並ばないようにする', 'no repeated, duplicated objects', 'duplicated objects'], ['v_blur', 'ぼやけ', 'くっきりと鮮明に仕上げる', 'sharp and crisp', 'blurry, low quality'],
   ['v_shadow', '不自然な影', '影は光の向きに合わせる', 'shadows that match the light direction', 'inconsistent shadows']]),
 dict(k='extra', t='付け足し（自由に）', sec='-', free='例：窓の外に桜が見える／色は #1F4E79 と #F2A900'),
]

# ---------- 手順（段） ----------
IMG_STEPS = [
  ('use', '用途と画風', ['ar', 'res', 'style', 'shoot', 'what']),
  ('who', '人物', ['num', 'rel', 'age', 'region', 'height', 'build', 'prop', 'posture']),
  ('face', '顔', ['fshape', 'eye', 'brow', 'eyecol', 'nose', 'lips', 'skint', 'fmark', 'beard', 'glasses']),
  ('hair', '髪', ['hlen', 'hstyle', 'harr', 'bang', 'htex', 'hcol', 'hcol2', 'hacc']),
  ('look', 'メイク・肌', ['makeup', 'skin']),
  ('wear', '服装', ['wtheme', 'job', 'top', 'outer', 'bottom', 'dress', 'shoes', 'wcol', 'wpat', 'wmat', 'fit', 'acc']),
  ('act', '表情・ポーズ', ['expr', 'inten', 'gaze', 'facing', 'pose', 'hand', 'item', 'act']),
  ('ani', '動物', ['anum', 'ani', 'dogb', 'catb', 'aage', 'acol', 'afur', 'apose', 'aexpr', 'anthro', 'awith']),
  ('veh', '乗り物', ['veh', 'vera', 'vcol', 'vfin', 'vstate', 'vhmove', 'vview']),
  ('food', '料理', ['fdish', 'fplate', 'fware', 'fstate', 'fprops']),
  ('obj', '物・商品', ['otype', 'oplace', 'obg', 'oshadow', 'odetail']),
  ('pl', '植物', ['plant', 'pstate']),
  ('land', '風景', ['terrain']),
  ('arch', '建物・室内', ['btype', 'istyle', 'aview']),
  ('cr', '空想', ['crtype', 'crmood', 'crtex', 'crsize']),
  ('diag', '図解', ['dtype', 'dcol', 'dline', 'dtext']),
  ('place', '場所と光', ['bg', 'sky', 'season', 'time', 'weather', 'light', 'ldir', 'lnote']),
  ('cam', 'カメラ', ['shot', 'pos', 'angle', 'lens', 'dof', 'cam', 'motion']),
  ('fin', '色と仕上げ', ['tone', 'mood', 'mat', 'sheet', 'text', 'font']),
  ('q', '画質・AI っぽさ', ['qual', 'real', 'avoid', 'extra']),
]

# ---------- 出力のまとまり：[キー, 日本語の頭, 英語の見出し, 見出しつきの見出し, 日本語のつなぎ] ----------
IMG_SECS = [
  ['body', '体つきは、', 'Body', '体つき', '、'], ['face', '顔立ちは、', 'Face', '顔', '、'], ['hair', '髪は、', 'Hair', '髪', '、'],
  ['look', 'メイクと肌は、', 'Makeup and skin', 'メイク・肌', '、'], ['wear', '服装は、', 'Outfit', '服装', '、'], ['acc', '身につけているのは、', 'Accessories', '身につけるもの', '、'],
  ['act', '', 'Expression and pose', '表情とポーズ', '。'], ['item', '持ち物は、', 'Props', '持ち物', '、'],
  ['ani', '', 'Animal details', '動物', '。'], ['veh', '', 'Vehicle details', '乗り物', '。'], ['food', '', 'Food styling', '料理', '。'], ['obj', '', 'Product details', '商品', '。'],
['arch', '', 'Interior and view', '建物・室内', '。'], ['cr', '', 'Creature details', '空想の生き物', '。'], ['diag', '', 'Diagram style', '図解', '。'],
  ['place', '場所は、', 'Setting', '場所', '、'], ['time', '', 'Time and weather', '季節・時間・天気', '、'], ['light', '光は、', 'Lighting', '光', '、'],
  ['cam', '', 'Camera', '構図とカメラ', '。'], ['color', '色と雰囲気は、', 'Color and mood', '色と雰囲気', '、'], ['mat', '素材の質感は、', 'Materials', '素材・質感', '、'],
  ['sheet', '', 'Layout', '設定画', '。'], ['qual', '', 'Image quality', '画質', '。'], ['real', '', 'Realism', '自然に見せる', '。'], ['avoid', '', 'Avoid', '仕上がりの注意', '。'],
]

# ---------- おまかせセット ----------
IMG_PRESETS = [
  dict(id='pr_kenshu', name='研修スライドの講師', s=dict(kind='kf', ar='a169', style='s_photo', shoot='sp_snap', num='n1', age='g30', region='rg_jp', build='bd_avg', hlen='hl_m', hstyle=['hs_str'], harr='ha_ear', hcol='hc_dbr', makeup=['mk_nat'], wtheme='wt_bc', wcol=['wc_nv', 'wc_wh'], expr='e_smile', gaze='gz_cam', pose='p_explain', hand=['hd_open'], bg='b_class', time='t_morn', light='l_win', shot='c_waist', angle='v_eye', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_skin', 're_hand'], avoid=['v_text'])),
  dict(id='pr_profile', name='ビジネスのプロフィール写真', s=dict(kind='km', ar='a45', style='s_photo', shoot='sp_id', num='n1', age='g40', region='rg_jp', build='bd_avg', posture='po_str', hlen='hl_s', hstyle=['hs_73'], hcol='hc_bk', beard='be_none', wtheme='wt_suit', acc=['ac_tie'], wcol=['wc_nv'], expr='e_soft', gaze='gz_cam', facing='fc_34', pose='p_stand', bg='b_grad', light='l_studio', ldir='ld_45', shot='c_bust', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_skin', 're_asym', 're_glam'], avoid=['v_text'])),
  dict(id='pr_team', name='社内報の2人', s=dict(kind='kp', ar='a32', style='s_photo', shoot='sp_snap', num='n2', rel='rl_cow', age='g30', region='rg_jp', wtheme='wt_office', expr='e_laugh', pose='p_talk', bg='b_meet', time='t_noon', light='l_soft', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_nat', mood=['m_bright', 'm_pro'], real=['re_skin', 're_hand', 're_life'], avoid=['v_text', 'v_extra'])),
  dict(id='pr_site', name='工場の現場', s=dict(kind='km', ar='a169', style='s_photo', shoot='sp_doc', num='n1', age='g50', region='rg_jp', build='bd_stocky', hlen='hl_vs', hcol='hc_gr', job='jb_factory', expr='e_focus', pose='p_check', bg='b_factory', light='l_soft', shot='c_waist', angle='v_low', lens='z_35', dof='d_bokeh', tone='o_cool', mood=['m_pro'], real=['re_wear', 're_hand', 're_light'])),
  dict(id='pr_ware', name='倉庫で働く人', s=dict(kind='kf', ar='a169', style='s_photo', shoot='sp_snap', num='n1', age='g20b', region='rg_jp', hlen='hl_m', harr='ha_low', hcol='hc_br', job='jb_ware', item=['i_scan'], expr='e_focus', gaze='gz_hand', pose='p_scan', bg='b_ware', light='l_soft', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', tone='o_nat', real=['re_wear', 're_hand', 're_bg'], avoid=['v_text'])),
  dict(id='pr_anime', name='アニメ風のキャラクター設定画', s=dict(kind='kf', ar='a169', style='s_anime', num='n1', age='g20a', prop='pr7', eye='ey_big', eyecol='ec_am', hlen='hl_semi', hstyle=['hs_wave'], bang='bg_see', hcol='hc_br', hcol2='c2_inner', wtheme='wt_street', top=['tp_hood'], bottom='bt_wide', shoes='sh_sneak', wcol=['wc_bk', 'wc_pk'], expr='e_smile', pose='p_stand', bg='b_plain', light='l_soft', sheet='sh_turn', qual=['q_line'], avoid=['v_text'])),
  dict(id='pr_kimono', name='着物のポートレート', s=dict(kind='kf', ar='a23', style='s_photo', shoot='sp_edit', num='n1', age='g20b', region='rg_jp', hlen='hl_l', harr='ha_updo', hacc=['hk_kan'], hcol='hc_bk', makeup=['mk_nat', 'mk_red'], wtheme='wt_kimono', wpat='wp_wa', expr='e_soft', facing='fc_34', pose='p_stand', bg='b_garden', season='se_aut', light='l_shade', shot='c_knee', lens='z_85', dof='d_f14', tone='o_film', mood=['m_calm'], real=['re_skin', 're_glam'])),
  dict(id='pr_night', name='夜の街（映画風）', s=dict(kind='km', ar='a219', style='s_cine', num='n1', age='g30', hlen='hl_s', hcol='hc_bk', outer='ot_trench', expr='e_think', gaze='gz_far', pose='p_walk', bg='b_city', time='t_night', weather='we_after', light='l_neon', shot='c_full', angle='v_low', lens='z_35', dof='d_bokeh', tone='o_teal', mood=['m_lonely'], real=['re_cam', 're_light'])),
  dict(id='pr_shiba', name='公園の柴犬', s=dict(kind='ka', ar='a45', style='s_photo', anum='an1', ani='an_dog', dogb='db_shiba', aage='aa_young', afur='af_fluffy', apose='ap_run', aexpr='ae_happy', bg='b_park', season='se_aut', time='t_gold', light='l_back', shot='c_full', angle='v_ground', lens='z_200', dof='d_bokeh', motion='mo_freeze', tone='o_warm', real=['re_cam'])),
  dict(id='pr_cat', name='窓辺の猫', s=dict(kind='ka', ar='a34', style='s_photo', anum='an1', ani='an_cat', catb='cb_cha', aage='aa_adult', apose='ap_sleep', aexpr='ae_sleepy', bg='b_home', time='t_morn', light='l_win', shot='c_full', lens='z_50', dof='d_f14', tone='o_warm', mood=['m_calm'], real=['re_cam', 're_life'])),
  dict(id='pr_tram', name='レトロな路面電車', s=dict(kind='kv', ar='a32', style='s_film', vera='ve_retro', veh='vh_tram', vcol=['vc_cr', 'vc_gr'], vhmove='vm_slow', vview='vw_34', bg='b_city', time='t_gold', light='l_soft', lens='z_35', motion='mo_pan', tone='o_film', mood=['m_retro'], avoid=['v_text'])),
  dict(id='pr_product', name='商品の写真（白背景）', s=dict(kind='kobj', ar='a45', style='s_photo', shoot='sp_prod', otype='ob_mug', oplace='op_stand', obg='og_white', oshadow='os_soft', odetail=['od_whole'], light='l_studio', angle='v_high', lens='z_85', dof='d_deep', tone='o_nat', qual=['q_detail', 'q_color'], avoid=['v_text'])),
  dict(id='pr_food', name='料理（真上から）', s=dict(kind='kfood', ar='a11', style='s_photo', shoot='sp_food', fdish='fd_teishoku', fplate='fp_home', fware='fw_wa', fstate=['fs_steam'], fprops=['fo_chop', 'fo_table'], time='t_morn', light='l_win', angle='v_top', lens='z_50', dof='d_deep', tone='o_warm', mood=['m_calm'])),
  dict(id='pr_poster', name='季節のポスター', s=dict(kind='kland', ar='a23', style='s_water', terrain='tr_country', sky='sk_blue', season='se_spr', time='t_morn', light='l_soft', pos='ps_top', tone='o_pastel', mood=['m_calm'], font='ft_min'), f=dict(text='春の研修 2027')),
  dict(id='pr_office', name='オフィスの内装', s=dict(kind='karch', ar='a169', style='s_photo', shoot='sp_arch', btype='bt_office', istyle='is_nat', aview='av_window', time='t_after', weather='we_clear', light='l_win', lens='z_24', dof='d_deep', tone='o_nat', mood=['m_clean'], real=['re_life', 're_light'])),
  dict(id='pr_icons', name='研修資料のアイコン', s=dict(kind='kdiag', ar='a169', style='s_flat', dtype='dt_icons', dcol='dc_2', dline='dl_round', dtext='dx_none', tone='o_nat', mood=['m_clean'], avoid=['v_text']), f=dict(what='購買・在庫・販売・会計の4つの業務')),
  dict(id='pr_robot', name='かわいいロボット', s=dict(kind='kcr', ar='a11', style='s_3d', crtype='cr_small', crmood='cm_cute', crtex=['ct_metal', 'ct_glow'], crsize='cs_palm', bg='b_office', light='l_soft', dof='d_bokeh', tone='o_pastel', mood=['m_fun'])),
]

# ---------- いまある画像を直す（変えたい所のボタン） ----------
IMG_EDIT_PARTS = ['背景', '服', '髪型', '髪の色', '表情', 'ポーズ', '天気・時間', '色', '画風', '物を消す', '物を足す', '文字']
IMG_EDIT_KEEP = ['顔立ち', '髪型', '服装', '表情', 'ポーズ', '背景', '光の向き', '構図', '画風', '色']

# ---------- 添付画像をもとに作る ----------
# 添付する画像（1枚目はかならず主役）：[キー, 表示, 日本語, 英語, 変えないものにするキー]
IMG_REF_IMGS = [
  ['o', '服の見本', '着せる服の見本', 'the clothing reference', 'wear'],
  ['ps', 'ポーズの見本', 'ポーズの見本', 'the pose reference', 'pose'],
  ['b', '背景の見本', '背景にする場所', 'the background reference', 'bgp'],
  ['it', '小物の見本', '持たせる小物', 'the prop reference', 'item'],
  ['s', '画風の見本', '画風の見本', 'the style reference', 'style'],
]
# 1枚目のまま変えないもの：[キー, 表示, 日本語, 英語, 人物だけか]
IMG_REF_KEEP = [
  ['face', '顔立ち', '顔立ち', 'face and facial features', 1], ['hair', '髪型', '髪型', 'hairstyle', 1], ['hcol', '髪の色', '髪の色', 'hair color', 1],
  ['body', '体格', '体格', 'body shape', 1], ['wear', '服装', '服装', 'clothing', 1], ['acc', '身につけるもの', 'めがねやアクセサリー', 'glasses and accessories', 1],
  ['expr', '表情', '表情', 'expression', 1], ['pose', 'ポーズ', 'ポーズ', 'pose', 0], ['col', '色・模様', '色と模様', 'colors and markings', 0],
  ['style', '画風', '画風', 'art style', 0], ['color', '色づかい', '全体の色づかい', 'overall color palette', 0],
]

# ---------- 高画質にする ----------
# [キー, 表示, 日本語, 英語, タグ]
IMG_UP_FIX = [
  ['up_res', '解像度を上げる', '解像度を上げて、細部までくっきりさせる', 'increase the resolution and bring out fine detail', 'high resolution, highly detailed'],
  ['up_sharp', 'ぼやけを直す', 'ぼやけやピンぼけを直す', 'fix softness and blur', 'sharp focus||blurry'],
  ['up_noise', 'ノイズを消す', 'ざらざらしたノイズを消す', 'remove noise and grain', 'clean image||noise, grain'],
  ['up_jpeg', '圧縮のブロックを消す', '圧縮でできたブロックや輪郭のにじみを消す', 'remove compression artifacts and halos', 'clean edges||jpeg artifacts'],
  ['up_old', '古い写真を直す', '古い写真の傷・ほこり・色あせを直す', 'repair scratches, dust and fading in the old photo', 'restored photo||scratches, dust, faded'],
  ['up_bw', '白黒に色をつける', '白黒の写真に、自然な色をつける', 'colorize the black-and-white photo with natural colors', 'colorized photo'],
  ['up_color', '色を自然に', '色かぶりを直し、色を自然にする', 'correct color casts for natural colors', 'natural colors||color cast'],
  ['up_light', '暗い所を明るく', '暗くつぶれた所を自然に明るくする', 'gently lift crushed shadows', 'balanced exposure||underexposed'],
  ['up_skin', '肌を自然に', '肌は修正しすぎず、毛穴まで自然に', 'keep skin natural with visible texture, no heavy retouching', 'natural skin texture||airbrushed'],
  ['up_ai', 'AI っぽさを消す', 'つるつるした CG のような質感と不自然な光をおさえ、写真らしくする', 'reduce the glossy CG look and unnatural lighting so it looks like a real photo', 'photorealistic||cgi, plastic, glossy'],
  ['up_text', '文字をくっきり', '画像の中の文字を、形を変えずにくっきりさせる', 'sharpen any text without changing the letters', 'legible text||garbled text'],
]
IMG_UP_KEEP = [
  ['face', '人物の顔立ち', '人物の顔立ち', "people's faces and identity"], ['expr', '表情', '表情', 'expressions'], ['comp', '構図', '構図とトリミング', 'composition and framing'],
  ['col', '色', '色', 'colors'], ['bg', '背景', '背景', 'background'], ['text', '文字の内容', '文字の内容', 'the exact wording of any text'],
]
IMG_UP_SIZE = [['us2', '2K', '2K', '2K'], ['us4', '4K', '4K', '4K']]

# ================= 動画 =================
# 各選択肢：[id, 表示, 日本語の言い方, 英語の言い方]。画像の項目（人物・場所・光など）も、同じキーで使う。
VID = [
 dict(k='vstyle', t='画風・動画の種類', one=True, opts=[
   ['vs_real', '実写のよう', '実写のような映像', 'A photorealistic live-action video'], ['vs_cine', '映画のよう', '映画のワンシーンのような映像', 'A cinematic film-like video'],
   ['vs_doc', 'ドキュメンタリー', 'ドキュメンタリーのような、ありのままの映像', 'An unstaged documentary-style video'], ['vs_cm', 'CM・商品紹介', 'CM のような商品紹介の映像', 'A polished commercial-style product video'],
   ['vs_sns', 'SNS の短い動画', 'SNS 向けのテンポのよい短い動画', 'A punchy short-form social video'], ['vs_vlog', 'vlog 風（手持ち）', 'スマホで撮った vlog のような映像', 'A handheld vlog-style video'],
   ['vs_mv', 'ミュージックビデオ風', 'ミュージックビデオのような映像', 'A music-video-style sequence'], ['vs_retro', '昔のフィルム映像', '昔のフィルムで撮ったような映像', 'A vintage film-footage look'],
   ['vs_anime', 'アニメ', 'アニメ風の映像', 'An anime-style animation'], ['vs_3d', '3D アニメ', 'やわらかい 3D アニメーション', 'A soft 3D animation'],
   ['vs_clay', 'ねんどのコマ撮り', 'ねんどのコマ撮り風の映像', 'A claymation stop-motion video'], ['vs_paper', '切り絵のアニメ', '切り絵が動くアニメーション', 'A paper cut-out animation'],
   ['vs_water', '水彩が動く', '水彩画が動くような映像', 'An animated watercolor painting'], ['vs_ink', '墨絵が動く', '墨絵が動くような映像', 'An animated ink-wash painting'],
   ['vs_pixel', 'ピクセルアート', 'ピクセルアートのアニメーション', 'A pixel-art animation'], ['vs_explain', '説明動画（図とアイコン）', '図やアイコンが動く説明動画', 'A motion-graphics explainer with icons and diagrams']]),
 dict(k='vsubj', t='主題をくわしく（自由に）', free='例：30代の女性の講師／白い子犬／赤い路面電車'),
 dict(k='mvp', t='動き（いくつでも）', on=P, opts=[
   ['mp_walk', '歩く', '歩く', 'walks'], ['mp_run', '走る', '走る', 'runs'], ['mp_turn', '振り向く', '振り向く', 'turns around'], ['mp_talk', '話す', 'カメラに向かって話す', 'speaks to the camera'],
   ['mp_laugh', '笑う', '笑顔になる', 'breaks into a smile'], ['mp_wave', '手を振る', '手を振る', 'waves'], ['mp_nod', 'うなずく', 'うなずく', 'nods'], ['mp_sit', '座る', '椅子に座る', 'sits down on a chair'],
   ['mp_stand', '立ち上がる', '立ち上がる', 'stands up'], ['mp_dance', '踊る', '踊る', 'dances'], ['mp_cook', '料理する', '料理をする', 'cooks'], ['mp_type', 'キーボードを打つ', 'キーボードを打つ', 'types on a keyboard'],
   ['mp_explain', '説明する', '身ぶりを交えて説明する', 'explains with gestures'], ['mp_shake', '握手する', '握手をする', 'shakes hands'], ['mp_clap', '拍手する', '拍手をする', 'claps'],
   ['mp_look', '遠くを見る', '遠くを見つめる', 'gazes into the distance'], ['mp_carry', '箱を運ぶ', '箱を運ぶ', 'carries a box'], ['mp_check', '点検する', '機械を点検する', 'inspects a machine'], ['mp_drink', '飲む', 'カップから飲む', 'sips from a cup']]),
 dict(k='mva', t='動き（いくつでも）', on=['ka'], opts=[
   ['ma_run', '走る', '走る', 'runs'], ['ma_jump', '跳ぶ', '跳びはねる', 'leaps'], ['ma_tail', 'しっぽを振る', 'しっぽを振る', 'wags its tail'], ['ma_tilt', '首をかしげる', '首をかしげる', 'tilts its head'],
   ['ma_sleep', '眠る', '眠る', 'sleeps'], ['ma_eat', '食べる', 'ごはんを食べる', 'eats'], ['ma_fly', '飛び立つ', '飛び立つ', 'takes flight'], ['ma_swim', '泳ぐ', '泳ぐ', 'swims'], ['ma_play', '遊ぶ', 'おもちゃで遊ぶ', 'plays with a toy']]),
 dict(k='mvv', t='動き（いくつでも）', on=['kv'], opts=[
   ['mv_pass', '走り抜ける', '目の前を走り抜ける', 'speeds past the camera'], ['mv_come', '近づいてくる', 'こちらへ近づいてくる', 'approaches the camera'], ['mv_away', '遠ざかる', '遠ざかっていく', 'drives away into the distance'],
   ['mv_curve', '曲がる', 'カーブを曲がる', 'takes a curve'], ['mv_depart', '発車する', 'ゆっくり発車する', 'pulls away slowly'], ['mv_take', '離陸する', '離陸する', 'takes off'], ['mv_wave', '波を切る', '波を切って進む', 'cuts through the waves']]),
 dict(k='mvfood', t='動き（いくつでも）', on=['kfood'], opts=[
   ['mf_steam', '湯気が立つ', '湯気が立ちのぼる', 'steam rises'], ['mf_sauce', 'ソースをかける', 'ソースがかかる', 'sauce is drizzled over it'], ['mf_pour', '注ぐ', '飲み物が注がれる', 'a drink is poured'],
   ['mf_cut', '切り分ける', 'ナイフで切り分けられる', 'it is sliced with a knife'], ['mf_melt', 'とろける', 'チーズがとろける', 'cheese melts and stretches'], ['mf_turn', '回る（ターンテーブル）', '台の上でゆっくり回る', 'it rotates slowly on a turntable']]),
 dict(k='mvobj', t='動き（いくつでも）', on=['kobj'], opts=[
   ['mo_rot', 'ゆっくり回る', 'ゆっくり回る', 'rotates slowly'], ['mo_float', '浮かぶ', 'ふわりと浮かぶ', 'floats gently in the air'], ['mo_open', '開く', 'ふたが開く', 'its lid opens'],
   ['mo_build', '組み立てられる', '部品が組み立てられていく', 'its parts assemble together'], ['mo_light', '光が流れる', '表面を光が流れる', 'a streak of light glides across its surface']]),
 dict(k='mvpl', t='動き（いくつでも）', on=['kpl'], opts=[
   ['mpl_bloom', '花が開く', '花が開いていく（タイムラプス）', 'blooms open in a time-lapse'], ['mpl_sway', '風にゆれる', '風にゆれる', 'sways in the breeze'],
   ['mpl_fall', '花びらが散る', '花びらが舞い散る', 'petals drift down'], ['mpl_rain', '雨つぶ', '葉に雨つぶが落ちる', 'raindrops fall on the leaves']]),
 dict(k='mvland', t='動き（いくつでも）', on=['kland'], opts=[
   ['ml_cloud', '雲が流れる', '雲が流れる', 'clouds drift across the sky'], ['ml_wave', '波が寄せる', '波が寄せては返す', 'waves roll in and out'], ['ml_tree', '木々がゆれる', '木々が風にゆれる', 'trees sway in the wind'],
   ['ml_sun', '日がのぼる', '日がのぼる', 'the sun rises'], ['ml_stars', '星が回る', '星が回る（タイムラプス）', 'stars wheel across the sky in a time-lapse'], ['ml_water', '水が流れる', '水が流れる', 'water flows']]),
 dict(k='mvarch', t='動き（いくつでも）', on=['karch'], opts=[
   ['mar_people', '人が行き交う', '人が行き交う', 'people pass through'], ['mar_light', '明かりがつく', '明かりが順につく', 'the lights switch on one by one'], ['mar_day', '昼から夜へ', '昼から夜へ移り変わる（タイムラプス）', 'day turns to night in a time-lapse']]),
 dict(k='mvcr', t='動き（いくつでも）', on=['kcr'], opts=[
   ['mc_wing', '羽ばたく', '大きく羽ばたく', 'flaps its wings'], ['mc_wake', '動き出す', 'ゆっくり動き出す', 'slowly comes to life'], ['mc_glow', '光る', '体が光る', 'its body glows'], ['mc_walk', '歩きまわる', 'あたりを歩きまわる', 'walks around']]),
 dict(k='mvdiag', t='動き（いくつでも）', on=['kdiag'], opts=[
   ['md_appear', '図が順に現れる', '図が1つずつ順に現れる', 'the elements appear one by one'], ['md_arrow', '矢印が動く', '矢印が流れに沿って動く', 'arrows move along the flow'], ['md_count', '数字が増える', '数字が増えていく', 'numbers count up']]),
 dict(k='vact', t='動きをくわしく（自由に）', free='例：ホワイトボードの前で、笑顔で説明を始める'),
 dict(k='vtime', t='時間ごとの動き（自由に）', free='例：[0-3秒] 窓の外を見る → [3-8秒] 振り向いてほほえむ'),
 dict(k='vspeed', t='動きの速さ', one=True, opts=[['vsp_slow', 'ゆっくり', '動きはゆっくり', 'Movements are slow and gentle.'], ['vsp_norm', 'ふつう', '動きは自然な速さ', 'Movements are at a natural speed.'], ['vsp_fast', '速い', '動きはすばやく', 'Movements are quick and energetic.']]),
 dict(k='vshot', t='ショット（写る範囲）', one=True, opts=[
   ['vh_ecu', '細部のアップ', '細部に寄ったアップで', 'an extreme close-up'], ['vh_cu', '顔のアップ', '顔のアップで', 'a close-up shot'], ['vh_med', '腰から上', '腰から上のミディアムショットで', 'a medium shot'],
   ['vh_full', '全身', '全身が入るように', 'a full shot'], ['vh_two', '2人が入る', '2人が入るツーショットで', 'a two-shot'], ['vh_wide', '引き（場所がわかる）', '場所全体がわかる引きの画で', 'a wide establishing shot'],
   ['vh_ots', '肩ごし', '肩ごしのショットで', 'an over-the-shoulder shot'], ['vh_pov', '主観（人物の目線）', '人物の目線（主観）で', 'a point-of-view shot']]),
 dict(k='vangle', t='カメラの角度', one=True, opts=[
   ['va_eye', '目の高さ', '目の高さから', 'at eye level'], ['va_low', '下から', '低い位置から見上げて', 'from a low angle'], ['va_high', '上から', '高い位置から見下ろして', 'from a high angle'],
   ['va_top', '真上から', '真上から', "from a top-down bird's-eye view"], ['va_ground', '地面すれすれ', '地面すれすれから', 'from ground level'], ['va_dutch', 'ななめに傾ける', 'カメラをななめに傾けて', 'with a Dutch (canted) angle']]),
 dict(k='vmove', t='カメラの動き', one=True, opts=[
   ['vm_static', '固定', 'カメラは固定。', 'The camera is static.'], ['vm_pan', 'パン（左右に首をふる）', 'カメラはゆっくり左から右へパンする。', 'The camera slowly pans from left to right.'],
   ['vm_tilt', 'ティルト（上下に首をふる）', 'カメラは下から上へ、ゆっくりティルトする。', 'The camera slowly tilts up.'], ['vm_dolly', 'ドリーイン（近づく）', 'カメラはゆっくり被写体に近づく（ドリーイン）。', 'The camera slowly dollies in toward the subject.'],
   ['vm_out', 'ドリーアウト（引いていく）', 'カメラはゆっくり被写体から引いていく（ドリーアウト）。', 'The camera slowly dollies out, revealing more of the scene.'],
   ['vm_truck', 'トラック（横に動く）', 'カメラは被写体と平行に、横へ動く（トラック）。', 'The camera trucks sideways alongside the subject.'], ['vm_follow', '後ろから追う', 'カメラは被写体の後ろから追いかける。', 'The camera follows the subject from behind.'],
   ['vm_lead', '前を進みながら撮る', 'カメラは被写体の前を後ろ向きに進みながら撮る。', 'The camera leads the subject, moving backward in front of it.'], ['vm_arc', '回りこむ（アーク）', 'カメラは被写体のまわりを、半周回りこむ。', 'The camera arcs halfway around the subject.'],
   ['vm_orbit', '1周する（オービット）', 'カメラは被写体のまわりを1周する。', 'The camera orbits a full circle around the subject.'], ['vm_zoom', 'ズーム', 'ゆっくりズームインする。', 'The camera slowly zooms in.'],
   ['vm_vertigo', '背景がのびる（ドリーズーム）', 'カメラは近づきながらズームアウトし、背景がのびて見える（ドリーズーム）。', 'A dolly zoom makes the background stretch while the subject stays the same size.'],
   ['vm_crane', 'クレーン（上がる）', 'カメラはクレーンで高く上がっていく。', 'The camera rises up on a crane.'], ['vm_drone', 'ドローン（空から）', 'ドローンで空から場所に近づく。', 'An aerial drone shot flies toward the scene.'],
   ['vm_fpv', 'FPV ドローンで駆け抜ける', 'FPV ドローンで、すばやく駆け抜ける。', 'A fast FPV drone shot weaves through the scene.'], ['vm_hand', '手持ち', '手持ちのカメラで、少しゆれる。', 'Handheld camera with a slight natural shake.'],
   ['vm_whip', 'すばやく振る（ホイップパン）', 'カメラをすばやく横に振る（ホイップパン）。', 'A quick whip pan sweeps across the scene.'], ['vm_roll', '画面が回る（ロール）', 'カメラがゆっくり回転する。', 'The camera slowly rolls, rotating the frame.']]),
 dict(k='vcamspd', t='カメラの速さ', one=True, opts=[['vc_slow', 'ゆっくり', 'カメラの動きはゆっくり、なめらかに', 'Camera motion is slow and smooth.'], ['vc_norm', 'ふつう', 'カメラの動きは自然な速さで', 'Camera motion is at a natural pace.'], ['vc_fast', '速い', 'カメラの動きは速く、勢いよく', 'Camera motion is fast and dynamic.']]),
 dict(k='vlens', t='レンズとピント', one=True, opts=[
   ['vl_wide', '広角', '広角レンズで撮る', 'Filmed with a wide-angle lens.'], ['vl_tele', '望遠', '望遠レンズで撮る', 'Filmed with a telephoto lens.'], ['vl_macro', 'マクロ', 'マクロレンズで細部を撮る', 'Filmed with a macro lens.'],
   ['vl_fish', '魚眼', '魚眼レンズで撮る', 'Filmed with a fisheye lens.'], ['vl_ana', 'アナモルフィック（横長のフレア）', 'アナモルフィックレンズで、横長の光のすじを入れる', 'Filmed with an anamorphic lens, with horizontal lens flares.'],
   ['vl_bokeh', '背景をぼかす', '背景をやわらかくぼかす', 'Shallow depth of field with a soft background.'], ['vl_rack', 'ピントを送る', '手前から奥へピントを送る', 'A rack focus shifts from the foreground to the background.']]),
 dict(k='vcut', t='カットの数', one=True, opts=[
   ['ct_one', '1カット（切りかえなし）', '1つの続いたショットで、場面は切りかえない', 'A single continuous shot. No scene cuts.'], ['ct_two', '2カット', '途中で1回、カメラを切りかえる（2つのショット）', 'Two shots, with one cut in the middle.'],
   ['ct_three', '3カット', '3つのショットに分けて見せる', 'Three shots, cutting between them.']]),
 dict(k='vpace', t='時間の流れ', one=True, opts=[
   ['vp_slow', 'ゆっくり', 'ゆったりしたペースで進む', 'The pacing is slow and gentle.'], ['vp_norm', 'ふつう', 'ふつうの速さで進む', 'The pacing is natural.'], ['vp_fast', 'テンポよく', 'テンポよく進む', 'The pacing is brisk and energetic.'],
   ['vp_slowmo', 'スローモーション', 'スローモーションで進む', 'It plays in slow motion.'], ['vp_lapse', 'タイムラプス', 'タイムラプス（早回し）で進む', 'It plays as a time-lapse.']]),
 dict(k='vaudio', t='音（いくつでも）', opts=[
   ['vo_line', 'セリフ', 'セリフ', 'dialogue'], ['vo_narr', 'ナレーション', 'ナレーション', 'voice-over narration'], ['vo_sfx', '効果音', '効果音', 'sound effects'], ['vo_amb', 'まわりの音', 'まわりの環境音', 'ambient sound'],
   ['vo_music', '音楽', '背景の音楽', 'background music'], ['vo_none', '音なし', '音なし', 'no audio']]),
 dict(k='vline', t='セリフ（入れるなら）', free='例：ようこそ、2027年の研修へ。'),
 dict(k='vvoice', t='声の調子', one=True, opts=[
   ['vv_bright', '明るい', '明るい声で', 'in a bright voice'], ['vv_calm', '落ち着いた', '落ち着いた声で', 'in a calm voice'], ['vv_gentle', 'やさしい', 'やさしい声で', 'in a gentle voice'],
   ['vv_strong', '力強い', '力強い声で', 'in a strong, confident voice'], ['vv_whisper', 'ささやく', 'ささやくように', 'in a whisper'], ['vv_slow', 'ゆっくり', 'ゆっくりと', 'slowly and clearly'], ['vv_crisp', 'はきはき', 'はきはきと', 'crisply and clearly']]),
 dict(k='vnarr', t='ナレーション（入れるなら）', free='例：毎日の仕事を、少しずつ楽に。'),
 dict(k='vamb', t='まわりの音', opts=[
   ['va_rain', '雨音', '雨音', 'rain'], ['va_wave', '波の音', '波の音', 'ocean waves'], ['va_bird', '鳥の声', '鳥の声', 'birdsong'], ['va_city', '街のざわめき', '街のざわめき', 'city bustle'],
   ['va_office', 'オフィスの物音', 'オフィスの物音', 'quiet office sounds'], ['va_factory', '工場の機械音', '工場の機械音', 'factory machinery'], ['va_wind', '風', '風の音', 'wind'],
   ['va_step', '足音', '足音', 'footsteps'], ['va_bug', '虫の声', '虫の声', 'insects chirping'], ['va_train', '電車の音', '電車の音', 'a passing train']]),
 dict(k='vsfx', t='効果音（自由に）', free='例：ドアが閉まる音、キーボードを打つ音'),
 dict(k='vmusic', t='音楽', one=True, opts=[
   ['vu_piano', 'ピアノ', 'やさしいピアノ', 'gentle piano music'], ['vu_guitar', 'アコースティックギター', 'アコースティックギター', 'acoustic guitar music'], ['vu_orch', 'オーケストラ', '壮大なオーケストラ', 'a sweeping orchestral score'],
   ['vu_jazz', 'ジャズ', '軽やかなジャズ', 'light jazz'], ['vu_elec', '電子音', '電子音のビート', 'an electronic beat'], ['vu_lofi', 'lo-fi', '落ち着いた lo-fi', 'mellow lo-fi music'], ['vu_wa', '和楽器', '和楽器', 'traditional Japanese instrumental music'],
   ['vu_pop', '明るいポップ', '明るいポップ', 'upbeat pop music'], ['vu_amb', '静かなアンビエント', '静かなアンビエント', 'quiet ambient music']]),
 dict(k='vratio', t='向き', one=True, opts=[['vr_169', '横（16:9）', '横長の16:9', '16:9 landscape'], ['vr_916', '縦（9:16）', '縦長の9:16', '9:16 vertical']]),
 dict(k='vlen', t='長さ', one=True, note='選べる長さは、道具と契約でちがいます（Gemini Omni 1.2 Flash は3〜15秒を1秒ずつ）。', opts=[
   ['vd_4', '4秒', '4秒', '4 seconds'], ['vd_6', '6秒', '6秒', '6 seconds'], ['vd_8', '8秒', '8秒', '8 seconds'], ['vd_10', '10秒', '10秒', '10 seconds'], ['vd_15', '15秒', '15秒', '15 seconds']]),
 dict(k='vres', t='解像度', one=True, note='1080p と 4K は、作ったあとに高画質にする（アップスケール）道具もあります。', opts=[
   ['vq_720', '720p', '720p', '720p'], ['vq_1080', '1080p', '1080p', '1080p'], ['vq_4k', '4K', '4K', '4K']]),
 dict(k='vreal', t='自然に見せる（AI っぽさを消す）', opts=[
   ['vr_phys', '重さのある自然な動き', '重さと勢いのある、物理的に自然な動きにする', 'Motion is physically plausible, with real weight and momentum.'],
   ['vr_same', '顔と服を変えない', '人物の顔・髪型・服は、最初から最後まで変えない', "The person's face, hair and clothing stay exactly the same from start to finish."],
   ['vr_flick', 'ちらつき・ゆがみなし', 'ちらつきや、形がとけるようなゆがみを出さない', 'No flickering, morphing or warping.'],
   ['vr_hand', '手の形をくずさない', '手と指の形は、ずっと自然なまま', 'Hands and fingers keep a natural shape throughout.'],
   ['vr_cam', '本物のカメラのゆれ', '本物のカメラで撮ったような、わずかな手ぶれ', 'Subtle, realistic handheld camera micro-movement.'],
   ['vr_blur', '自然なモーションブラー', '速い動きには自然なモーションブラー', 'Natural motion blur on fast movement.'],
   ['vr_light', '光と影を動きに合わせる', '光と影は、動きに合わせて自然に変わる', 'Light and shadows change naturally with the movement.'],
   ['vr_lip', '口の動きをセリフに合わせる', '口の動きはセリフに合わせる', 'Lip movements are synced to the dialogue.'],
   ['vr_text', '文字をくずさない', '画面の文字は、くずれず読めるまま', 'Any on-screen text stays legible and stable.']]),
 dict(k='vavoid', t='入れたくないもの', opts=[
   ['vx_text', '文字・字幕', '画面に文字や字幕は入れない', 'No on-screen text or subtitles.'], ['vx_logo', 'ロゴ', 'ロゴは入れない', 'No logos.'], ['vx_music', '音楽', '音楽は入れない', 'No music.'],
   ['vx_line', 'セリフ', 'セリフは入れない', 'No dialogue.'], ['vx_cut', '急な切りかえ', '急な場面の切りかえはしない', 'No abrupt scene cuts.'], ['vx_extra', '人が増える', '指定していない人を出さない', 'No extra people appear.'],
   ['vx_blur', 'ぼやけ', 'くっきりと鮮明に', 'Sharp and clear, no blur.']]),
 dict(k='vextra', t='付け足し（自由に）', free='例：最後の1秒は、ロゴを入れる余白のために静止'),
]
VID_STEPS = [
  ('what', '何を', ['vstyle', 'vsubj', 'num', 'age', 'region', 'build', 'hlen', 'hcol', 'wtheme', 'job', 'wcol', 'ani', 'dogb', 'catb', 'veh', 'vera', 'vcol', 'fdish', 'otype', 'plant', 'terrain', 'btype', 'crtype', 'dtype']),
  ('act', '動き', ['mvp', 'mva', 'mvv', 'mvfood', 'mvobj', 'mvpl', 'mvland', 'mvarch', 'mvcr', 'mvdiag', 'expr', 'vact', 'vtime', 'vspeed']),
  ('cam', 'カメラ', ['vshot', 'vangle', 'vmove', 'vcamspd', 'vlens', 'vcut']),
  ('feel', '場所と光', ['bg', 'sky', 'season', 'time', 'weather', 'light', 'tone', 'mood', 'vpace']),
  ('snd', '音', ['vaudio', 'vline', 'vvoice', 'vnarr', 'vamb', 'vsfx', 'vmusic']),
  ('q', '長さと仕上がり', ['vratio', 'vlen', 'vres', 'vreal', 'vavoid', 'vextra']),
]
VID_MODES = [('gem', 'Gemini（日本語）'), ('en', '英語（どの AI でも）'), ('head', '見出しつき')]
# 作り方：[キー, 表示]
VID_HOW = [('text', '文章から作る'), ('i2v', '画像を動かす'), ('fl', '最初と最後のコマ'), ('ref', '参照画像でそろえる'), ('edit', '動画を直す')]
VID_REF = [['p', '人物・キャラクター', '人物（キャラクター）', 'the character'], ['o', '物・商品', '物（商品）', 'the product'], ['s', '画風', '画風', 'the visual style'], ['m', '動きの見本（短い動画）', '動きの見本', 'the motion reference clip']]
VID_EDIT_PARTS = ['物を消す', '物を替える', '背景', '服', '天気・時間', '色', 'カメラの動き', '音', 'セリフ']
IMG_MODES = [('gem', 'Gemini（自然な文・日本語）'), ('gemen', 'Gemini・ChatGPT（英語）'), ('head', '見出しつき（どの AI でも）'), ('sd', 'Stable Diffusion 系（タグ）'), ('mj', 'Midjourney')]
