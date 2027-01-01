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
   ['p_stand', '立つ', 'まっすぐ立っている', 'standing upright', 'standing'], ['p_contra', '片足に体重をかける', '片足に体重をかけて立っている', 'standing with weight on one leg', 'contrapposto'],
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
   ['v_high', 'やや上から', 'カメラは少し上から見下ろす', 'from a slightly high angle', 'high angle'], ['v_top', '真上から', 'カメラは真上から', 'from directly overhead', 'top-down view'],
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
  ['place', '場所は、', 'Setting', '場所', '、'], ['time', '', 'Time and weather', '季節・行事・時間・天気', '、'], ['light', '光は、', 'Lighting', '光', '、'],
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
   ['mpl_bloom', '花が開く', '花が開いていく（タイムラプス）', 'the flowers bloom open in a time-lapse'], ['mpl_sway', '風にゆれる', '風にゆれる', 'the plants sway in the breeze'],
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
   ['va_eye', '目の高さ', '目の高さから', 'at eye level'], ['va_low', '下から', '低い位置から見上げて', 'from a low angle'], ['va_high', 'やや上から', '少し高い位置から見下ろして', 'from a slightly high angle'],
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
  ('what', '何を', ['vstyle', 'vsubj', 'num', 'age', 'region', 'build', 'hlen', 'hcol', 'wtheme', 'job', 'wcol', 'ani', 'dogb', 'catb', 'aage', 'veh', 'vera', 'vcol', 'fdish', 'otype', 'plant', 'terrain', 'btype', 'crtype', 'dtype']),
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

# ================= 拡充（2026-12-30 第2版：仕事とプライベートの用途・場面・行事） =================
_G = {g['k']: g for g in IMG}
def _ext(k, opts):
    ids = {o[0] for o in _G[k]['opts']}
    for o in opts:
        assert o[0] not in ids, (k, o[0]); ids.add(o[0])
    _G[k]['opts'] += opts
def _order(k, groups):
    """[(小見出し, [id…]), …] の順に並べ、小見出しを div に入れる。のこりは最後"""
    g = _G[k]; byid = {o[0]: o for o in g['opts']}; out = []; div = {}
    for lab, ids in groups:
        for i, x in enumerate(ids):
            assert x in byid, (k, x)
            if i == 0: div[x] = lab
            out.append(byid.pop(x))
    assert not byid, (k, sorted(byid))
    g['opts'] = out; g['div'] = div
def _add(after_step, groups, steps=IMG_STEPS):
    for g in groups: IMG.append(g); _G[g['k']] = g

# ---- 用途（仕事・暮らし・あいさつ・創作）----
_add('use', [dict(k='purpose', t='用途', one=True, rnd=False, sec='-', note='何に使うかを書くと、AI が構図や余白を合わせやすくなります（Gemini の資料）。', opts=[
  ['pu_slide', '研修・会議のスライド', '研修や会議のスライドに入れる画像。文字を重ねても読みやすいように', 'an image for a training or meeting slide, with room for overlaid text to stay readable', 'presentation slide image'],
  ['pu_doc', '資料・マニュアルの説明図', '資料やマニュアルで手順を説明する画像。要点がひと目で分かるように', 'an explanatory image for a manual, with the key point clear at a glance', 'manual illustration'],
  ['pu_news', '社内報・広報', '社内報の記事に使う写真。自然で親しみやすく', 'a photo for a company newsletter, natural and friendly', 'newsletter photo'],
  ['pu_recruit', '採用ページ', '採用ページで職場の雰囲気を伝える画像。明るく、信頼できる印象に', 'a recruiting-page image that conveys a bright, trustworthy workplace', 'recruitment photo'],
  ['pu_product', '商品・サービスの紹介', '商品やサービスを紹介する画像。主役がはっきり分かるように', 'an image introducing a product or service, with the hero subject unmistakable', 'product showcase'],
  ['pu_ad', '広告・バナー', 'Web 広告のバナーに使う画像。小さく表示しても主役が分かるように', 'an online ad banner that still reads clearly at a small size', 'advertising banner'],
  ['pu_web', 'Web サイトのメイン画像', 'Web サイトの一番上に置くメイン画像。横に文字を置く余白を空けて', 'a website hero image with empty space beside the subject for a headline', 'website hero image, copy space'],
  ['pu_event', 'イベントの告知', 'イベントの告知ポスターに使う画像。にぎわいが伝わるように', 'an event announcement poster image that feels lively', 'event poster'],
  ['pu_profile', '仕事のプロフィール', '名刺や社員紹介に使うプロフィール写真', 'a professional profile photo for a business card or staff page', 'professional headshot'],
  ['pu_report', '報告書・提案書の表紙', '報告書や提案書の表紙に使う画像。落ち着いた印象で', 'a calm, polished cover image for a report or proposal', 'report cover'],
  ['pu_onlinebg', 'オンライン会議の背景', 'オンライン会議の背景に使う画像。人が前に立っても見やすく、真ん中はすっきりと', 'a video-call background that stays uncluttered in the center where a person will appear', 'virtual background'],
  ['pu_icon', 'SNS のアイコン', 'SNS のアイコンに使う画像。小さな丸に切り抜いても分かるように', 'a social media avatar that still reads when cropped into a small circle', 'avatar, profile icon'],
  ['pu_post', 'SNS の投稿', 'SNS に投稿する画像。目を引くけれど自然に', 'an eye-catching but natural social media post', 'social media post'],
  ['pu_story', 'SNS のストーリー', 'SNS のストーリーに使う縦長の画像。上と下に文字を置く余白を空けて', 'a vertical story image with space at the top and bottom for text', 'vertical story'],
  ['pu_wall', 'スマホの待ち受け', 'スマホの待ち受け画像。時計やアイコンが重なる上と下はすっきりと', 'a phone wallpaper, keeping the top and bottom clean for the clock and icons', 'phone wallpaper'],
  ['pu_pcwall', 'パソコンの壁紙', 'パソコンの壁紙。アイコンが並ぶ左側はすっきりと', 'a desktop wallpaper, keeping the left side clean for icons', 'desktop wallpaper'],
  ['pu_blog', 'ブログの見出し画像', 'ブログ記事の見出しに使う画像', 'a header image for a blog post', 'blog header image'],
  ['pu_thumb', '動画のサムネイル', '動画のサムネイル。小さくても主役と表情が分かるように', 'a video thumbnail where the subject and expression read even when small', 'video thumbnail'],
  ['pu_memory', '思い出の1枚', '旅行や休日の思い出の写真のように', 'like a cherished photo from a trip or a day off', 'memory photo'],
  ['pu_petmemo', 'ペットの記念', 'ペットの記念に残す写真のように', 'like a keepsake portrait of a beloved pet', 'pet portrait'],
  ['pu_room', '部屋に飾るアート', '部屋に飾るアートポスター', 'an art print to hang on a wall at home', 'wall art print'],
  ['pu_nenga', '年賀状', '年賀状に使う画像。新年らしく、おめでたい雰囲気で', 'a New Year greeting card image with a festive, auspicious feel', 'new year card'],
  ['pu_summer', '暑中見舞い', '暑中見舞いのはがきに使う、涼しげな画像', 'a cool, refreshing image for a summer greeting card', 'summer greeting card'],
  ['pu_xmas', 'クリスマスカード', 'クリスマスカードに使う画像', 'a Christmas card image', 'christmas card'],
  ['pu_bday', '誕生日カード', '誕生日を祝うカードに使う画像', 'a birthday card image', 'birthday card'],
  ['pu_wed', '結婚式のウェルカムボード', '結婚式のウェルカムボードに使う画像。上品で、ふたりの名前を入れる余白を空けて', 'an elegant wedding welcome board with space for the couple’s names', 'wedding welcome board'],
  ['pu_thanks', 'お礼のカード', 'お礼の気持ちを伝えるカードに使う、やさしい画像', 'a gentle image for a thank-you card', 'thank you card'],
  ['pu_invite', '招待状', 'パーティーの招待状に使う画像', 'an image for a party invitation', 'invitation card'],
  ['pu_cover', '本の表紙', '本の表紙に使う絵。上と下に題名と著者名を入れる余白を空けて', 'a book cover with space at the top and bottom for the title and author name', 'book cover'],
  ['pu_illust', '小説の挿絵', '小説の挿絵。場面の空気が伝わるように', 'an illustration for a novel that captures the mood of the scene', 'novel illustration'],
  ['pu_chara', 'キャラクターの設定', 'キャラクターの設定に使う絵。服と特徴がよく分かるように', 'a character design image that clearly shows the outfit and features', 'character design'],
  ['pu_book', '絵本の1ページ', '絵本の1ページ。やさしく、分かりやすく', 'a gentle, easy-to-read picture-book page', 'picture book page'],
  ['pu_game', 'ゲームの素材', 'ゲームの素材に使う絵。背景は単色ですっきりと', 'a game asset on a plain single-color background', 'game asset'],
  ['pu_sticker', 'ステッカー・スタンプ', 'ステッカーやスタンプに使う絵。太い白いふちどりをつけ、背景は単色で', 'a sticker design with a thick white outline on a plain background', 'sticker, white border'],
  ['pu_goods', 'グッズの柄（T シャツ・トート）', 'T シャツやトートバッグに印刷する柄。背景は単色で、形がはっきりと', 'a print design for a T-shirt or tote bag, with bold shapes on a plain background', 'tshirt print design'],
  ['pu_logo', 'ロゴの案', 'ロゴの案。シンプルな形で、小さくしても分かるように', 'a logo concept with a simple shape that works at small sizes', 'logo design, simple'],
  ['pu_music', '音楽のジャケット', '音楽のジャケットに使う正方形の絵', 'a square album cover artwork', 'album cover']])])
_ext('purpose', [['pu_bridal', '結婚式の前撮り・記念写真', '結婚式の前撮りや記念写真。上品で、晴れの日の空気が伝わるように', 'an elegant wedding-day or pre-wedding portrait that captures the feeling of a special day', 'wedding portrait']])
_order('purpose', [('仕事・学び', ['pu_slide', 'pu_doc', 'pu_news', 'pu_recruit', 'pu_product', 'pu_ad', 'pu_web', 'pu_event', 'pu_profile', 'pu_report', 'pu_onlinebg']),
  ('暮らし・SNS', ['pu_icon', 'pu_post', 'pu_story', 'pu_wall', 'pu_pcwall', 'pu_blog', 'pu_thumb', 'pu_memory', 'pu_petmemo', 'pu_room']),
  ('季節のあいさつ・お祝い', ['pu_nenga', 'pu_summer', 'pu_xmas', 'pu_bday', 'pu_wed', 'pu_bridal', 'pu_thanks', 'pu_invite']),
  ('創作・グッズ', ['pu_cover', 'pu_illust', 'pu_chara', 'pu_book', 'pu_game', 'pu_sticker', 'pu_goods', 'pu_logo', 'pu_music'])])

# ---- 場面（人物が何をしているか）----
_add('act', [dict(k='scene', t='場面', one=True, on=P, sec='act', opts=[
  ['sc_meet', '会議で話し合う', '会議で話し合っている場面', 'a scene of people discussing in a meeting', 'meeting'], ['sc_present', '発表する', '人前で発表している場面', 'a scene of giving a presentation', 'presentation'],
  ['sc_train', '研修で学ぶ', '研修で学んでいる場面', 'a scene of learning in a training session', 'training session'], ['sc_interview', '面接', '面接の場面', 'a job interview scene', 'job interview'],
  ['sc_remote', '在宅で仕事', '家で仕事をしている場面', 'a scene of working from home', 'working from home'], ['sc_serve', '接客する', 'お客さまに接客している場面', 'a scene of serving a customer', 'customer service'],
  ['sc_site', '現場で作業', '現場で作業している場面', 'a scene of hands-on work on site', 'on-site work'], ['sc_success', 'チームで成功を喜ぶ', 'チームで成功を喜んでいる場面', 'a scene of a team celebrating a success', 'team celebration'],
  ['sc_cafe', 'カフェでくつろぐ', '休日にカフェでくつろいでいる場面', 'a scene of relaxing at a cafe on a day off', 'relaxing at cafe'], ['sc_read', '読書', '読書を楽しんでいる場面', 'a scene of enjoying a book', 'reading'],
  ['sc_game', 'ゲームを楽しむ', 'ゲームを楽しんでいる場面', 'a scene of enjoying a video game', 'playing video games'], ['sc_movie', '映画を見る', '部屋で映画を見ている場面', 'a scene of watching a movie at home', 'watching movie'],
  ['sc_shop', '買い物', '買い物を楽しんでいる場面', 'a scene of enjoying shopping', 'shopping'], ['sc_walk', '散歩', 'のんびり散歩している場面', 'a scene of a leisurely walk', 'leisurely walk'],
  ['sc_morning', '朝の身じたく', '朝の身じたくをしている場面', 'a scene of getting ready in the morning', 'morning routine'], ['sc_night', '夜のくつろぎ', '夜、部屋でくつろいでいる場面', 'a scene of unwinding at home at night', 'relaxing at night'],
  ['sc_cookhome', '家で料理', '家で料理をしている場面', 'a scene of cooking at home', 'cooking at home'], ['sc_cleanup', '片づけ・掃除', '部屋を片づけている場面', 'a scene of tidying up a room', 'tidying up'],
  ['sc_travel', '旅行', '旅行を楽しんでいる場面', 'a scene of enjoying a trip', 'travel'], ['sc_picnic', 'ピクニック', 'ピクニックをしている場面', 'a picnic scene', 'picnic'],
  ['sc_hanami', '花見', '桜の下で花見をしている場面', 'a cherry-blossom viewing scene', 'hanami'], ['sc_fes', '夏祭り', '夏祭りを楽しんでいる場面', 'a summer festival scene', 'summer festival'],
  ['sc_fire', '花火を見る', '花火を見上げている場面', 'a scene of watching fireworks', 'watching fireworks'], ['sc_camp', 'キャンプ', 'キャンプを楽しんでいる場面', 'a camping scene', 'camping'],
  ['sc_bbq', 'バーベキュー', 'バーベキューを楽しんでいる場面', 'a barbecue scene', 'barbecue'], ['sc_party', 'パーティー', 'パーティーを楽しんでいる場面', 'a party scene', 'party'],
  ['sc_bday', '誕生日を祝う', '誕生日を祝っている場面', 'a birthday celebration scene', 'birthday celebration'], ['sc_wedding', '結婚式', '結婚式の場面', 'a wedding scene', 'wedding'],
  ['sc_hatsu', '初詣', '神社に初詣に来た場面', 'a New Year shrine visit scene', 'new year shrine visit'], ['sc_xmas', 'クリスマス', 'クリスマスを過ごしている場面', 'a Christmas scene', 'christmas'],
  ['sc_run', 'ランニング', 'ランニングをしている場面', 'a running scene', 'running'], ['sc_yoga', 'ヨガ', 'ヨガをしている場面', 'a yoga scene', 'yoga'], ['sc_gym', '筋トレ', 'ジムで体をきたえている場面', 'a scene of working out at the gym', 'workout'],
  ['sc_hike', '登山', '山を登っている場面', 'a hiking scene', 'hiking'], ['sc_ski', 'スキー・スノーボード', '雪山ですべっている場面', 'a skiing scene on a snowy mountain', 'skiing'], ['sc_surf', 'サーフィン', 'サーフィンをしている場面', 'a surfing scene', 'surfing'],
  ['sc_cycle', 'サイクリング', 'サイクリングをしている場面', 'a cycling scene', 'cycling'], ['sc_golf', 'ゴルフ', 'ゴルフをしている場面', 'a golf scene', 'golf'], ['sc_tennis', 'テニス', 'テニスをしている場面', 'a tennis scene', 'tennis'],
  ['sc_soccer', 'サッカー', 'サッカーをしている場面', 'a soccer scene', 'soccer'], ['sc_fish', '釣り', '釣りをしている場面', 'a fishing scene', 'fishing'], ['sc_garden', 'ガーデニング', '庭の手入れをしている場面', 'a gardening scene', 'gardening'],
  ['sc_paint', '絵を描く', '絵を描いている場面', 'a scene of painting a picture', 'painting'], ['sc_music', '楽器を演奏', '楽器を演奏している場面', 'a scene of playing an instrument', 'playing instrument'],
  ['sc_sing', '歌う', '歌っている場面', 'a singing scene', 'singing'], ['sc_photo', '写真を撮る', '写真を撮って歩いている場面', 'a scene of walking around taking photos', 'photography walk']])])
_order('scene', [('仕事・学び', ['sc_meet', 'sc_present', 'sc_train', 'sc_interview', 'sc_remote', 'sc_serve', 'sc_site', 'sc_success']),
  ('暮らし', ['sc_cafe', 'sc_read', 'sc_game', 'sc_movie', 'sc_shop', 'sc_walk', 'sc_morning', 'sc_night', 'sc_cookhome', 'sc_cleanup']),
  ('おでかけ・行事', ['sc_travel', 'sc_picnic', 'sc_hanami', 'sc_fes', 'sc_fire', 'sc_camp', 'sc_bbq', 'sc_party', 'sc_bday', 'sc_wedding', 'sc_hatsu', 'sc_xmas']),
  ('スポーツ・趣味', ['sc_run', 'sc_yoga', 'sc_gym', 'sc_hike', 'sc_ski', 'sc_surf', 'sc_cycle', 'sc_golf', 'sc_tennis', 'sc_soccer', 'sc_fish', 'sc_garden', 'sc_paint', 'sc_music', 'sc_sing', 'sc_photo'])])

# ---- 季節の行事 ----
_add('place', [dict(k='event', t='季節の行事・お祝い', one=True, sec='time', opts=[
  ['ev_newyear', '正月', '門松や鏡もちのある正月', 'during the Japanese New Year, with kadomatsu and kagami mochi decorations', 'japanese new year decorations'],
  ['ev_setsubun', '節分', '豆まきをする節分', 'during Setsubun, with roasted beans for the bean-throwing ritual', 'setsubun'],
  ['ev_valentine', 'バレンタイン', 'チョコレートとハートのあるバレンタイン', 'on Valentine’s Day, with chocolates and hearts', 'valentine'],
  ['ev_hina', 'ひな祭り', '桃の花とひな人形のあるひな祭り', 'during the Doll Festival, with peach blossoms and hina dolls', 'hinamatsuri'],
  ['ev_hanami', '花見', '満開の桜の下の花見', 'at a cherry-blossom viewing under full bloom', 'hanami'],
  ['ev_tanabata', '七夕', '短冊をつるした笹のある七夕', 'during Tanabata, with paper wishes hung on bamboo', 'tanabata'],
  ['ev_natsu', '夏祭り', 'ちょうちんと屋台の並ぶ夏祭り', 'at a summer festival with paper lanterns and food stalls', 'summer festival, lanterns'],
  ['ev_hanabi', '花火大会', '大きな花火が上がる花火大会', 'at a fireworks festival with big fireworks overhead', 'fireworks festival'],
  ['ev_tsukimi', 'お月見', 'すすきと団子をそなえたお月見', 'at a moon-viewing night with pampas grass and dango', 'tsukimi'],
  ['ev_halloween', 'ハロウィン', 'かぼちゃのランタンのあるハロウィン', 'on Halloween, with jack-o’-lanterns', 'halloween, jack-o-lantern'],
  ['ev_xmas', 'クリスマス', 'ツリーと明かりのかがやくクリスマス', 'at Christmas, with a glowing tree and lights', 'christmas, christmas tree'],
  ['ev_nye', '大みそか', '年越しを待つ大みそか', 'on New Year’s Eve, waiting for the new year', 'new years eve'],
  ['ev_bday', '誕生日', '風船とケーキのある誕生日', 'at a birthday with balloons and a cake', 'birthday, balloons'],
  ['ev_wedding', '結婚式', '花で飾られた結婚式', 'at a wedding decorated with flowers', 'wedding decorations'],
  ['ev_ceremony', '入社式・式典', '晴れやかな入社式や式典', 'at a bright, formal welcome ceremony', 'ceremony'],
  ['ev_thanks', '母の日・父の日', '感謝を伝える母の日・父の日', 'on Mother’s Day or Father’s Day, a day for giving thanks', 'gratitude'],
])])

for st, grp in (('use', 'purpose'), ('act', 'scene'), ('place', 'event')):
    for i, (k, t, ks) in enumerate(IMG_STEPS):
        if k == st:
            if grp == 'purpose': ks.insert(0, grp)
            elif grp == 'scene': ks.insert(0, grp)
            else: ks.insert(ks.index('season'), grp)

# ---- 用途と比：ラベルを暮らしの用途にも ----
for o in _G['ar']['opts']:
    o[1] = {'a11': 'アイコン・正方形（1:1）', 'a45': 'SNS の投稿（4:5）', 'a34': '縦の写真（3:4）', 'a43': '横の写真（4:3）', 'a169': 'スライド・サムネ・PC の壁紙（16:9）',
            'a916': 'スマホの壁紙・ストーリー（9:16）', 'a32': '写真のプリント（3:2）', 'a23': 'ポスター・はがき・本の表紙（2:3）', 'a219': '映画のような横長（21:9）'}[o[0]]
    o[3] = {'a11': 'a square image', 'a169': 'a slide, thumbnail or desktop wallpaper', 'a916': 'a phone wallpaper or story', 'a23': 'a poster, postcard or book cover'}.get(o[0], o[3])

# ---- 画風 ----
_ext('style', [
  ['s_bw', '白黒写真', '白黒の写真', 'a black-and-white photograph', 'black and white photo'], ['s_old', '色あせた昔の写真', '色あせた昔の写真', 'a faded vintage photograph', 'vintage faded photo'],
  ['s_selfie', '自撮り風', 'スマホで撮った自撮りのような写真', 'a smartphone selfie-style photo', 'selfie'], ['s_dio', 'ジオラマ（ミニチュア）', 'ミニチュアのジオラマを撮ったような写真', 'a photo of a miniature diorama', 'miniature diorama'],
  ['s_gouache', 'ガッシュ（不透明水彩）', 'ガッシュで描いた、マットな絵', 'a matte gouache painting', 'gouache painting'], ['s_acryl', 'アクリル画（厚塗り）', '絵の具を厚く塗ったアクリル画', 'a thick impasto acrylic painting', 'impasto acrylic'],
  ['s_crayon', 'クレヨン', 'クレヨンで描いた絵', 'a crayon drawing', 'crayon drawing'], ['s_lino', '版画（リノカット）', 'リノリウム版画のような絵', 'a linocut print', 'linocut print'],
  ['s_emb', '刺しゅう', '布に刺しゅうしたような絵', 'an embroidered artwork on fabric', 'embroidery'], ['s_realpaint', '写実的な絵画', '写真のように細かく描いた写実画', 'a hyperrealistic painting', 'hyperrealistic painting'],
  ['s_chalk', '黒板のチョーク絵', '黒板にチョークで描いた絵', 'a chalk drawing on a blackboard', 'chalkboard art'], ['s_mosaic', 'モザイク画', '小さなタイルを並べたモザイク画', 'a tile mosaic', 'mosaic'],
  ['s_manuscript', '古い写本の挿絵', 'ヨーロッパの古い写本の挿絵のような絵', 'an illuminated medieval manuscript illustration', 'illuminated manuscript'], ['s_nouveau', 'アール・ヌーヴォー', '曲線の飾りの多いアール・ヌーヴォーの絵', 'an Art Nouveau illustration with flowing ornamental lines', 'art nouveau'],
  ['s_sticker', 'ステッカー（白いふちどり）', '太い白いふちどりのあるステッカーのようなイラスト', 'a die-cut sticker illustration with a thick white border', 'sticker, white border, die-cut'], ['s_comic', 'アメコミ風', '太い線と強い影のアメリカンコミックのような絵', 'an American comic-book style illustration with bold ink lines', 'comic book style'],
  ['s_gekiga', '劇画', '写実的で線の細かい白黒の劇画', 'a gritty, detailed black-and-white gekiga manga drawing', 'gekiga, detailed manga'], ['s_yume', 'ゆめかわいい', '淡いパステルの、ゆめかわいいイラスト', 'a dreamy pastel "yume-kawaii" illustration', 'pastel dreamy cute'],
  ['s_lofi', 'lo-fi のイラスト', '落ち着いた色の lo-fi なイラスト', 'a calm lo-fi style illustration', 'lofi illustration'], ['s_vapor', 'ヴェイパーウェイブ', 'ピンクと水色のヴェイパーウェイブの絵', 'a vaporwave artwork in pink and cyan', 'vaporwave'],
  ['s_neonsign', 'ネオンサイン', 'ネオン管で描いたような絵', 'an artwork drawn in glowing neon tubes', 'neon sign art'], ['s_blue', '設計図（青焼き）', '青地に白い線の設計図のような絵', 'a blueprint-style drawing with white lines on blue', 'blueprint'],
  ['s_amigurumi', '編みぐるみ', '毛糸で編んだ編みぐるみ', 'a crocheted amigurumi figure', 'amigurumi, crochet'], ['s_felt', '羊毛フェルト', '羊毛フェルトで作った人形', 'a needle-felted wool figure', 'needle felted'],
  ['s_origami', '折り紙', '折り紙で作ったような立体', 'an origami paper sculpture', 'origami'], ['s_papercraft', 'ペーパークラフト', '紙を組み立てたペーパークラフト', 'a papercraft model', 'papercraft'],
  ['s_glasswork', 'ガラス細工', '透きとおったガラス細工', 'a delicate glass sculpture', 'glass sculpture'], ['s_plush', 'ぬいぐるみ', 'やわらかなぬいぐるみ', 'a soft plush toy', 'plush toy'],
  ['s_holo', 'ホログラム', '光るホログラムのような映像', 'a glowing holographic projection', 'hologram'], ['s_isoroom', '小さな部屋の 3D', 'ななめ上から見た小さな部屋の 3D の模型', 'an isometric 3D miniature room', 'isometric 3d room']])
_order('style', [('写真', ['s_photo', 's_cine', 's_doc', 's_film', 's_polar', 's_bw', 's_old', 's_selfie', 's_dio']),
  ('絵画・手描き', ['s_water', 's_oil', 's_gouache', 's_acryl', 's_realpaint', 's_pencil', 's_cpen', 's_pastel', 's_crayon', 's_chalk', 's_ink', 's_ukiyo', 's_lino', 's_cut', 's_emb', 's_glass', 's_mosaic', 's_manuscript', 's_nouveau']),
  ('イラスト・漫画', ['s_anime', 's_manga', 's_gekiga', 's_comic', 's_chibi', 's_yume', 's_book', 's_line', 's_flat', 's_iso', 's_icon', 's_sticker', 's_lofi', 's_retro', 's_pop', 's_vapor', 's_cyber', 's_neonsign', 's_blue', 's_pixel']),
  ('立体・素材', ['s_3d', 's_r3d', 's_lowpoly', 's_isoroom', 's_voxel', 's_clay', 's_fig', 's_amigurumi', 's_felt', 's_plush', 's_origami', 's_papercraft', 's_glasswork', 's_holo'])])

# ---- 背景・場所 ----
_ext('bg', [
  ['b_cowork', 'コワーキングスペース', 'コワーキングスペース', 'a coworking space', 'coworking space'], ['b_homeoffice', '自宅の仕事机', '自宅の仕事机', 'a home office desk', 'home office'],
  ['b_lobby', '受付・ロビー', '会社の受付ロビー', 'a company reception lobby', 'reception lobby'], ['b_server', 'サーバールーム', 'サーバールーム', 'a server room', 'server room'],
  ['b_constr', '建設現場', '建設現場', 'a construction site', 'construction site'], ['b_farm', '畑・ビニールハウス', '畑とビニールハウス', 'farm fields and greenhouses', 'farm, greenhouse'], ['b_proktchn', '店の厨房', 'レストランの厨房', 'a restaurant kitchen', 'commercial kitchen'],
  ['b_bedroom', '寝室', '寝室', 'a bedroom', 'bedroom'], ['b_balcony', 'ベランダ', 'ベランダ', 'a balcony', 'balcony'], ['b_yard', '家の庭', '家の庭', 'a home garden', 'backyard garden'], ['b_window', '窓辺', '明るい窓辺', 'a bright windowsill', 'windowsill'],
  ['b_dining', '食卓', '家の食卓', 'a dining table at home', 'dining table'], ['b_cabin', '森の小屋', '森の中の小屋', 'a cabin in the woods', 'forest cabin'],
  ['b_amuse', '遊園地', '遊園地', 'an amusement park', 'amusement park'], ['b_aqua', '水族館', '水族館の大きな水槽の前', 'in front of a large aquarium tank', 'aquarium'], ['b_zoo', '動物園', '動物園', 'a zoo', 'zoo'],
  ['b_shrine', '神社の参道', '神社の参道', 'a shrine approach path', 'shrine path'], ['b_onsen', '温泉旅館', '温泉旅館', 'a hot-spring inn', 'onsen ryokan'], ['b_matsuri', '夏祭りの屋台', '夏祭りの屋台の並ぶ通り', 'a street lined with summer festival stalls', 'festival stalls'],
  ['b_hanabi', '花火の夜空の下', '花火が上がる夜空の下', 'under a night sky filled with fireworks', 'fireworks night sky'], ['b_camp', 'キャンプ場', 'キャンプ場', 'a campsite', 'campsite'], ['b_ski', 'スキー場', '雪山のスキー場', 'a snowy ski resort', 'ski resort'],
  ['b_resort', '南の島のビーチ', '南の島のビーチ', 'a tropical island beach', 'tropical beach'], ['b_euro', 'ヨーロッパの石畳の街', 'ヨーロッパの石畳の街', 'a cobblestone European street', 'european cobblestone street'], ['b_nightmkt', 'アジアの夜市', 'アジアの夜市', 'an Asian night market', 'night market'],
  ['b_chapel', '結婚式のチャペル', '結婚式のチャペル', 'a wedding chapel', 'wedding chapel'], ['b_live', 'ライブ会場', 'ライブ会場', 'a concert venue', 'concert stage'], ['b_cinema', '映画館', '映画館', 'a movie theater', 'movie theater'],
  ['b_museum', '美術館', '美術館', 'an art museum', 'art museum'], ['b_train', '電車の中', '電車の中', 'inside a train', 'train interior'], ['b_car', '車の中', '車の中', 'inside a car', 'car interior'], ['b_plane', '飛行機の窓辺', '飛行機の窓辺', 'by an airplane window', 'airplane window'],
  ['b_roof', 'ビルの屋上', 'ビルの屋上', 'a building rooftop', 'rooftop'], ['b_lake', '湖のほとり', '湖のほとり', 'a lakeside', 'lakeside'], ['b_fflower', '花畑', '一面の花畑', 'a field of flowers', 'flower field'],
  ['b_sakura', '桜並木', '桜並木', 'a path lined with cherry trees', 'cherry blossom path'], ['b_momiji', '紅葉の山道', '紅葉の山道', 'a mountain path in autumn colors', 'autumn forest path'], ['b_beach', '砂浜', '砂浜', 'a sandy beach', 'beach'],
  ['b_undersea', '海の中', '海の中', 'underwater in the sea', 'underwater'], ['b_clouds', '雲の上', '雲の上', 'above the clouds', 'above the clouds'],
  ['b_castle', '古城', 'ヨーロッパの古城', 'an old European castle', 'castle'], ['b_maglib', '魔法の図書館', '本が宙に浮く魔法の図書館', 'a magical library with floating books', 'magic library'],
  ['b_future', '近未来の街', '近未来の街', 'a near-future city', 'futuristic city'], ['b_station2', '宇宙ステーション', '宇宙ステーションの中', 'inside a space station', 'space station'], ['b_dream', '夢の中のような空間', '夢の中のような空間', 'a dreamlike space', 'dreamlike']])
_order('bg', [('仕事', ['b_office', 'b_meet', 'b_class', 'b_cowork', 'b_homeoffice', 'b_lobby', 'b_factory', 'b_ware', 'b_constr', 'b_lab', 'b_server', 'b_shop', 'b_proktchn', 'b_hosp', 'b_farm', 'b_stage']),
  ('暮らし', ['b_home', 'b_kitchen', 'b_dining', 'b_bedroom', 'b_window', 'b_balcony', 'b_yard', 'b_cafe', 'b_lib', 'b_gym', 'b_night', 'b_cabin']),
  ('おでかけ', ['b_city', 'b_station', 'b_train', 'b_car', 'b_airport', 'b_plane', 'b_road', 'b_country', 'b_park', 'b_amuse', 'b_aqua', 'b_zoo', 'b_museum', 'b_cinema', 'b_live', 'b_roof', 'b_shrine', 'b_garden', 'b_onsen', 'b_matsuri', 'b_hanabi', 'b_camp', 'b_ski', 'b_resort', 'b_euro', 'b_nightmkt', 'b_chapel']),
  ('自然', ['b_forest', 'b_sakura', 'b_momiji', 'b_fflower', 'b_lake', 'b_sea', 'b_beach', 'b_mount', 'b_snow', 'b_undersea', 'b_clouds']),
  ('空想・背景だけ', ['b_fantasy', 'b_castle', 'b_maglib', 'b_future', 'b_space', 'b_station2', 'b_dream', 'b_studio', 'b_plain', 'b_grad', 'b_bokeh'])])

# ---- ポーズ ----
_ext('pose', [
  ['p_nap', 'うたた寝', 'ソファでうたた寝している', 'dozing on a sofa', 'napping'], ['p_bike', '自転車に乗る', '自転車に乗っている', 'riding a bicycle', 'riding bicycle'],
  ['p_hike', '山道を登る', '山道を登っている', 'hiking up a mountain trail', 'hiking'], ['p_umb', '傘をさして歩く', '傘をさして歩いている', 'walking with an umbrella', 'walking with umbrella'],
  ['p_lookup', '空を見上げる', '空を見上げている', 'looking up at the sky', 'looking up at sky'], ['p_high5', 'ハイタッチ', 'ハイタッチをしている', 'giving a high five', 'high five'],
  ['p_hug', 'ハグ', 'やさしくハグしている', 'sharing a warm hug', 'hug'], ['p_toast', '乾杯', 'グラスで乾杯している', 'raising glasses in a toast', 'toast, cheers'],
  ['p_eat', '食事をする', '食事をしている', 'eating a meal', 'eating'], ['p_selfie', '自撮りする', 'スマホで自撮りしている', 'taking a selfie with a smartphone', 'taking selfie'],
  ['p_sing', 'マイクで歌う', 'マイクを持って歌っている', 'singing into a microphone', 'singing'], ['p_paint', '絵を描く', 'キャンバスに絵を描いている', 'painting on a canvas', 'painting'],
  ['p_water', '花に水をやる', '花に水をやっている', 'watering flowers', 'watering plants'], ['p_shopbag', '買い物袋を持つ', '買い物袋を持って歩いている', 'walking with shopping bags', 'shopping bags'],
  ['p_pet', '子犬を抱く', '小さな子犬を抱いている', 'holding a small puppy', 'holding puppy'], ['p_yoga', 'ヨガのポーズ', 'ヨガのポーズをとっている', 'holding a yoga pose', 'yoga pose'], ['p_breath', '深呼吸', '目を閉じて深呼吸している', 'taking a deep breath with eyes closed', 'deep breath']])
_order('pose', [('立つ', ['p_stand', 'p_contra', 'p_arms', 'p_hip', 'p_pocket', 'p_lean']),
  ('座る・休む', ['p_sit', 'p_cross', 'p_floor', 'p_squat', 'p_kneel', 'p_relax', 'p_nap']),
  ('動く', ['p_walk', 'p_run', 'p_jump', 'p_stretch', 'p_dance', 'p_bike', 'p_hike', 'p_umb', 'p_lookup']),
  ('身ぶり・2人で', ['p_wave', 'p_point', 'p_bow', 'p_shake', 'p_high5', 'p_hug', 'p_toast', 'p_clap', 'p_cheer', 'p_think', 'p_talk']),
  ('仕事', ['p_pc', 'p_write', 'p_explain', 'p_phone', 'p_carry', 'p_check', 'p_scan', 'p_drive']),
  ('暮らし・趣味', ['p_read', 'p_cup', 'p_eat', 'p_cook', 'p_selfie', 'p_photo', 'p_guitar', 'p_sing', 'p_paint', 'p_water', 'p_shopbag', 'p_pet', 'p_yoga', 'p_breath'])])

# ---- 表情 ----
_ext('expr', [
  ['e_proud', '得意げ', '得意げな表情', 'a proud, pleased expression', 'smug'], ['e_kind', 'やさしいまなざし', 'やさしいまなざし', 'a kind, gentle gaze', 'gentle eyes'],
  ['e_mischief', 'いたずらっぽい', 'いたずらっぽい表情', 'a mischievous expression', 'mischievous smile'], ['e_awe', '見とれる', '見とれている表情', 'an awestruck expression', 'awestruck'],
  ['e_blank', '真顔', '真顔', 'a neutral, straight face', 'neutral expression'], ['e_nervous', '緊張している', '緊張した表情', 'a nervous expression', 'nervous'],
  ['e_pout', 'ふくれっつら', 'ふくれっつら', 'a pouting expression', 'pouting'], ['e_tear', '涙ぐむ', 'うっすら涙ぐんだ表情', 'eyes slightly teary with emotion', 'teary eyes']])

# ---- 服装 ----
_ext('wtheme', [
  ['wt_fem', 'フェミニン', 'やわらかなフェミニンな服', 'soft feminine clothing', 'feminine fashion'], ['wt_amekaji', 'アメカジ', 'アメリカンカジュアル', 'American casual style', 'americana casual'],
  ['wt_used', '古着', '古着のコーディネート', 'a thrifted vintage outfit', 'thrift fashion'], ['wt_trad', 'トラッド', 'トラッドな服', 'classic preppy style', 'preppy'],
  ['wt_punk', 'パンク', 'パンクな服', 'punk fashion', 'punk fashion'], ['wt_gothic', 'ゴシック', '黒を基調にしたゴシックな服', 'gothic fashion in black', 'gothic fashion'],
  ['wt_resort', 'リゾート', 'リゾートの軽やかな服', 'light resort wear', 'resort wear'], ['wt_guest', '結婚式のゲスト', '結婚式のゲストの装い', 'wedding guest attire', 'wedding guest outfit'],
  ['wt_wdress', 'ウェディングドレス', 'ウェディングドレス', 'a wedding gown', 'wedding dress'], ['wt_tux', 'タキシード', 'タキシード', 'a tuxedo', 'tuxedo'],
  ['wt_stage', 'ステージ衣装', 'ステージ衣装', 'a stage performance outfit', 'stage outfit'], ['wt_wamod', '和モダン', '和の柄を取り入れたモダンな服', 'modern clothing with Japanese patterns', 'japanese modern fashion'],
  ['wt_jinbei', '甚平', '甚平', 'a jinbei summer outfit', 'jinbei'], ['wt_pajama', 'パジャマ', 'パジャマ', 'pajamas', 'pajamas'],
  ['wt_halloween', 'ハロウィンの仮装', 'ハロウィンの仮装（魔女やかぼちゃ）', 'a Halloween costume, like a witch or a pumpkin', 'halloween costume'], ['wt_santa', 'サンタの衣装', 'サンタクロースの衣装', 'a Santa Claus outfit', 'santa costume'],
  ['wt_ninja', '忍者', '忍者の装束', 'a ninja outfit', 'ninja outfit'], ['wt_samurai', '侍', '侍の装い', 'a samurai outfit', 'samurai outfit'], ['wt_hero', 'ヒーローのスーツ（オリジナル）', 'オリジナルのヒーローのスーツ', 'an original superhero suit', 'original superhero suit']])
_G['wtheme']['fo'] = ['wt_wdress', 'wt_fem']; _G['wtheme']['mo'] = ['wt_tux']
_order('wtheme', [('仕事', ['wt_suit', 'wt_bc', 'wt_office', 'wt_work']),
  ('ふだん', ['wt_casual', 'wt_smart', 'wt_fem', 'wt_trad', 'wt_amekaji', 'wt_used', 'wt_street', 'wt_minimal', 'wt_mode', 'wt_vintage', 'wt_punk', 'wt_gothic', 'wt_room', 'wt_pajama']),
  ('おでかけ・式', ['wt_outdoor', 'wt_sport', 'wt_resort', 'wt_formal', 'wt_guest', 'wt_wdress', 'wt_tux', 'wt_stage']),
  ('和装', ['wt_kimono', 'wt_yukata', 'wt_hakama', 'wt_jinbei', 'wt_wamod', 'wt_edo']),
  ('行事・空想', ['wt_halloween', 'wt_santa', 'wt_fantasy', 'wt_sf', 'wt_steam', 'wt_ninja', 'wt_samurai', 'wt_hero'])])
_ext('job', [
  ['jb_vet', '獣医', '白衣を着た獣医', 'a veterinarian in a white coat', 'veterinarian'], ['jb_pharm', '薬剤師', '白衣を着た薬剤師', 'a pharmacist in a white coat', 'pharmacist'],
  ['jb_baker', 'パン職人', 'パン職人のエプロンと帽子', 'a baker’s apron and cap', 'baker'], ['jb_florist', '花屋', '花屋のエプロン', 'a florist’s apron', 'florist'],
  ['jb_garden', '庭師', '庭師の作業着', 'gardener’s work clothes', 'gardener'], ['jb_carp', '大工', '大工の作業着と道具ベルト', 'carpenter work clothes with a tool belt', 'carpenter'],
  ['jb_photog', 'カメラマン', 'カメラを持ったカメラマンの服', 'a photographer’s outfit with a camera', 'photographer'], ['jb_lib', '司書', '図書館の司書の服', 'a librarian’s outfit', 'librarian'],
  ['jb_guide', 'ツアーガイド', 'ツアーガイドの服と小さな旗', 'a tour guide outfit with a small flag', 'tour guide'], ['jb_trainer', 'スポーツのトレーナー', 'スポーツのトレーナーのウェア', 'a sports trainer’s athletic wear', 'fitness trainer'],
  ['jb_driver', '運転士', '運転士の制服と帽子', 'a train driver uniform and cap', 'train driver'], ['jb_designer', 'デザイナー', 'デザイナーらしいシンプルな服', 'a designer’s simple, stylish outfit', 'designer'],
  ['jb_writer', '作家', '書斎で仕事をする作家の服', 'a writer’s comfortable study clothes', 'writer']])
_ext('top', [['tp_aloha', 'アロハシャツ', 'アロハシャツ', 'an aloha shirt', 'aloha shirt'], ['tp_graphic', '絵柄の T シャツ', '絵柄の入った T シャツ', 'a graphic T-shirt', 'graphic tee'], ['tp_frill', 'フリルのブラウス', 'フリルのついたブラウス', 'a frilled blouse', 'frilled blouse']])
_G['top']['fo'] = _G['top'].get('fo', []) + ['tp_frill']
_ext('outer', [['ot_cape', 'ケープ', 'ケープ', 'a cape', 'cape'], ['ot_poncho', 'ポンチョ', 'ポンチョ', 'a poncho', 'poncho'], ['ot_coach', 'コーチジャケット', 'コーチジャケット', 'a coach jacket', 'coach jacket'], ['ot_fleece', 'フリース', 'フリースの上着', 'a fleece jacket', 'fleece jacket']])
_ext('bottom', [['bt_overall', 'オーバーオール', 'オーバーオール', 'overalls', 'overalls'], ['bt_hakama2', '袴（はかま）', '袴', 'hakama trousers', 'hakama']])
_ext('dress', [['dr_resort', 'リゾートワンピース', '軽やかなリゾートワンピース', 'a breezy resort dress', 'resort dress'], ['dr_tiered', 'ティアードワンピース', '段のあるティアードワンピース', 'a tiered dress', 'tiered dress']])
_ext('shoes', [['sh_heels', '低めのヒール', '低めのヒール', 'low heels', 'low heels'], ['sh_rain', 'レインブーツ', 'レインブーツ', 'rain boots', 'rain boots'], ['sh_slip', 'スリッポン', 'スリッポン', 'slip-on shoes', 'slip-ons'], ['sh_zori', '草履', '草履', 'zori sandals', 'zori']])
_G['shoes']['fo'] = _G['shoes'].get('fo', []) + ['sh_heels']
_ext('acc', [
  ['ac_straw', '麦わら帽子', '麦わら帽子', 'a straw hat', 'straw hat'], ['ac_crown', '花冠', '花冠', 'a flower crown', 'flower crown'], ['ac_veil', 'ベール', 'ベール', 'a bridal veil', 'veil'],
  ['ac_santa', 'サンタの帽子', 'サンタの帽子', 'a Santa hat', 'santa hat'], ['ac_cam', '首から下げたカメラ', '首から下げたカメラ', 'a camera hanging from the neck', 'camera strap'],
  ['ac_hp', 'ヘッドホン', 'ヘッドホン', 'headphones', 'headphones'], ['ac_swatch', 'スマートウォッチ', 'スマートウォッチ', 'a smartwatch', 'smartwatch'], ['ac_susp', 'サスペンダー', 'サスペンダー', 'suspenders', 'suspenders']])
_G['acc']['fo'] = _G['acc'].get('fo', []) + ['ac_veil']
_ext('item', [
  ['i_cake', 'ケーキ', 'ケーキ', 'a cake', 'cake'], ['i_balloon', '風船', '風船', 'balloons', 'balloons'], ['i_spark', '手持ち花火', '手持ち花火', 'a sparkler', 'sparkler'],
  ['i_wine', 'ワイングラス', 'ワイングラス', 'a wine glass', 'wine glass'], ['i_gift', 'プレゼントの箱', 'プレゼントの箱', 'a wrapped gift box', 'gift box'], ['i_suitcase', 'スーツケース', 'スーツケース', 'a suitcase', 'suitcase'],
  ['i_map', '地図', '紙の地図', 'a paper map', 'map'], ['i_sketch', 'スケッチブック', 'スケッチブック', 'a sketchbook', 'sketchbook'], ['i_violin', 'バイオリン', 'バイオリン', 'a violin', 'violin'],
  ['i_rod', '釣りざお', '釣りざお', 'a fishing rod', 'fishing rod'], ['i_ball', 'ボール', 'ボール', 'a ball', 'ball'], ['i_racket', 'ラケット', 'ラケット', 'a racket', 'racket'],
  ['i_mat', 'ヨガマット', 'ヨガマット', 'a yoga mat', 'yoga mat'], ['i_dumbbell', 'ダンベル', 'ダンベル', 'a dumbbell', 'dumbbell'], ['i_leash', '犬のリード', '犬のリード', 'a dog leash', 'dog leash'],
  ['i_ctrl', 'ゲームのコントローラー', 'ゲームのコントローラー', 'a game controller', 'game controller'], ['i_letter', '手紙', '手紙', 'a letter', 'letter'], ['i_lantern', 'ちょうちん', 'ちょうちん', 'a paper lantern', 'paper lantern'],
  ['i_uchiwa', 'うちわ', 'うちわ', 'a round paper fan', 'uchiwa fan'], ['i_shopbag', '買い物袋', '買い物袋', 'shopping bags', 'shopping bag'], ['i_ice', 'アイスクリーム', 'アイスクリーム', 'an ice cream cone', 'ice cream']])

# ---- 光・天気・色・雰囲気 ----
_ext('light', [
  ['l_komore', '木もれ日', '木の葉のあいだからさす木もれ日', 'dappled sunlight through leaves', 'dappled sunlight'], ['l_sunset', '夕日', '低い夕日の光', 'low warm sunset light', 'sunset light'],
  ['l_moon', '月明かり', '青白い月明かり', 'pale moonlight', 'moonlight'], ['l_fire', '花火の光', '花火に照らされた光', 'light from bursting fireworks', 'fireworks light'],
  ['l_bonfire', 'たき火', 'ゆらめくたき火の光', 'flickering campfire light', 'campfire light'], ['l_illumi', 'イルミネーション', 'きらめくイルミネーションの光', 'twinkling festive illuminations', 'fairy lights'],
  ['l_stained', 'ステンドグラスの光', 'ステンドグラスを通した色の光', 'colored light through stained glass', 'stained glass light'], ['l_water', '水面のゆらめく光', '水面に反射してゆらめく光', 'shimmering light reflected off water', 'caustics, water reflections']])
_ext('weather', [['we_petal', '花びらが舞う', '花びらが舞う', 'with petals drifting in the air', 'falling petals'], ['we_leaf', '落ち葉が舞う', '落ち葉が舞う', 'with autumn leaves drifting down', 'falling leaves'], ['we_haze', 'かすみ', 'うっすらかすみがかかる', 'in a soft haze', 'haze']])
_ext('tone', [['o_jp', '和の色（藍・朱・金）', '藍・朱・金などの和の色', 'traditional Japanese colors such as indigo, vermilion and gold', 'japanese traditional colors'],
  ['o_neon', 'ネオンカラー', '鮮やかなネオンカラー', 'vivid neon colors', 'neon colors'], ['o_earth', 'アースカラー', '土や木のようなアースカラー', 'earthy natural tones', 'earth tones'], ['o_gold', '金と黒', '金と黒の高級感のある色', 'luxurious black and gold', 'black and gold']])
_ext('mood', [['m_cozy', 'ほっこり', 'ほっこりした雰囲気', 'a cozy, heartwarming mood', 'cozy'], ['m_romance', 'ロマンチック', 'ロマンチックな雰囲気', 'a romantic mood', 'romantic'],
  ['m_festive', 'おめでたい', 'おめでたい雰囲気', 'a festive, celebratory mood', 'festive'], ['m_dreamy', '夢のよう', '夢のような雰囲気', 'a dreamy mood', 'dreamy'],
  ['m_epic', '壮大', '壮大な雰囲気', 'an epic, grand mood', 'epic'], ['m_quiet', 'しずか', 'しずかな雰囲気', 'a hushed, quiet mood', 'serene'], ['m_cute', 'かわいい', 'かわいい雰囲気', 'a cute mood', 'cute'], ['m_fresh', 'さわやか', 'さわやかな雰囲気', 'a fresh, breezy mood', 'refreshing']])
_ext('font', [['ft_pop', 'ポップ体', '元気なポップ体', 'a playful bubbly typeface', 'bubbly font'], ['ft_cute', 'かわいい手書き', 'かわいい丸い手書きの文字', 'cute rounded handwriting', 'cute handwritten font'],
  ['ft_chalk', 'チョークの文字', '黒板のチョークの文字', 'chalkboard lettering', 'chalk lettering'], ['ft_neon', 'ネオンの文字', 'ネオン管の文字', 'glowing neon lettering', 'neon text'],
  ['ft_retro', 'レトロな看板の文字', 'レトロな看板の文字', 'retro signboard lettering', 'retro lettering'], ['ft_script', '英字の筆記体', '英字の筆記体', 'an elegant script typeface', 'script font']])

# ---- 動物 ----
_ext('ani', [
  ['an_hedge', 'ハリネズミ', 'ハリネズミ', 'hedgehog', 'hedgehog'], ['an_ferret', 'フェレット', 'フェレット', 'ferret', 'ferret'], ['an_buncho', '文鳥', '文鳥', 'Java sparrow', 'java sparrow'],
  ['an_enaga', 'シマエナガ', 'シマエナガ', 'long-tailed tit', 'long-tailed tit'], ['an_chick', 'ひよこ', 'ひよこ', 'chick', 'chick'], ['an_kingyo', '金魚', '金魚', 'goldfish', 'goldfish'],
  ['an_alpaca', 'アルパカ', 'アルパカ', 'alpaca', 'alpaca'], ['an_capy', 'カピバラ', 'カピバラ', 'capybara', 'capybara'], ['an_redpanda', 'レッサーパンダ', 'レッサーパンダ', 'red panda', 'red panda'],
  ['an_koala', 'コアラ', 'コアラ', 'koala', 'koala'], ['an_seaotter', 'ラッコ', 'ラッコ', 'sea otter', 'sea otter'], ['an_seal', 'アザラシ', 'アザラシ', 'seal', 'seal'], ['an_squirrel', 'リス', 'リス', 'squirrel', 'squirrel'],
  ['an_sloth', 'ナマケモノ', 'ナマケモノ', 'sloth', 'sloth'], ['an_hippo', 'カバ', 'カバ', 'hippopotamus', 'hippo'], ['an_camel', 'ラクダ', 'ラクダ', 'camel', 'camel'], ['an_wolf', 'オオカミ', 'オオカミ', 'wolf', 'wolf'],
  ['an_crane', 'ツル', 'ツル', 'red-crowned crane', 'crane bird'], ['an_swan', '白鳥', '白鳥', 'swan', 'swan'], ['an_flamingo', 'フラミンゴ', 'フラミンゴ', 'flamingo', 'flamingo'],
  ['an_jelly', 'クラゲ', 'クラゲ', 'jellyfish', 'jellyfish'], ['an_octo', 'タコ', 'タコ', 'octopus', 'octopus'], ['an_shark', 'サメ', 'サメ', 'shark', 'shark'],
  ['an_beetle', 'カブトムシ', 'カブトムシ', 'rhinoceros beetle', 'rhinoceros beetle'], ['an_ladybug', 'テントウムシ', 'テントウムシ', 'ladybug', 'ladybug']])
_order('ani', [('ペット', ['an_dog', 'an_cat', 'an_rab', 'an_ham', 'an_hedge', 'an_ferret', 'an_parrot', 'an_buncho', 'an_kingyo', 'an_turtle']),
  ('身近・家畜', ['an_bird', 'an_enaga', 'an_chick', 'an_horse', 'an_cow', 'an_sheep', 'an_pig', 'an_alpaca', 'an_capy', 'an_squirrel', 'an_tanuki', 'an_fox', 'an_deer']),
  ('動物園', ['an_panda', 'an_redpanda', 'an_koala', 'an_bear', 'an_lion', 'an_tiger', 'an_wolf', 'an_ele', 'an_gir', 'an_hippo', 'an_camel', 'an_monkey', 'an_sloth', 'an_owl', 'an_peng', 'an_flamingo', 'an_crane', 'an_swan']),
  ('海・水辺', ['an_dolph', 'an_whale', 'an_seaotter', 'an_seal', 'an_otter', 'an_fish', 'an_jelly', 'an_octo', 'an_shark', 'an_frog']),
  ('虫・むかし', ['an_bfly', 'an_beetle', 'an_ladybug', 'an_dino'])])
_ext('dogb', [
  ['db_mame', '豆柴', '豆柴', 'mame shiba', 'mame shiba'], ['db_spitz', '日本スピッツ', '日本スピッツ', 'Japanese Spitz', 'japanese spitz'], ['db_shih', 'シーズー', 'シーズー', 'Shih Tzu', 'shih tzu'],
  ['db_malt', 'マルチーズ', 'マルチーズ', 'Maltese', 'maltese'], ['db_york', 'ヨークシャーテリア', 'ヨークシャーテリア', 'Yorkshire Terrier', 'yorkshire terrier'], ['db_pug', 'パグ', 'パグ', 'pug', 'pug'],
  ['db_boston', 'ボストンテリア', 'ボストンテリア', 'Boston Terrier', 'boston terrier'], ['db_jack', 'ジャックラッセルテリア', 'ジャックラッセルテリア', 'Jack Russell Terrier', 'jack russell terrier'],
  ['db_schn', 'ミニチュアシュナウザー', 'ミニチュアシュナウザー', 'miniature schnauzer', 'miniature schnauzer'], ['db_cav', 'キャバリア', 'キャバリア', 'Cavalier King Charles Spaniel', 'cavalier'],
  ['db_samoyed', 'サモエド', 'サモエド', 'Samoyed', 'samoyed'], ['db_bern', 'バーニーズマウンテンドッグ', 'バーニーズマウンテンドッグ', 'Bernese Mountain Dog', 'bernese mountain dog'], ['db_dober', 'ドーベルマン', 'ドーベルマン', 'Doberman', 'doberman']])
_ext('catb', [
  ['cb_chashiro', '茶白', '茶白の猫', 'orange-and-white cat', 'orange and white cat'], ['cb_shirokuro', '白黒', '白黒の猫', 'black-and-white cat', 'black and white cat'], ['cb_persian', 'ペルシャ', 'ペルシャ猫', 'Persian cat', 'persian cat'],
  ['cb_norw', 'ノルウェージャンフォレストキャット', 'ノルウェージャンフォレストキャット', 'Norwegian Forest Cat', 'norwegian forest cat'], ['cb_brit', 'ブリティッシュショートヘア', 'ブリティッシュショートヘア', 'British Shorthair', 'british shorthair'],
  ['cb_somali', 'ソマリ', 'ソマリ', 'Somali cat', 'somali cat'], ['cb_sib', 'サイベリアン', 'サイベリアン', 'Siberian cat', 'siberian cat'], ['cb_bengal', 'ベンガル', 'ベンガル', 'Bengal cat', 'bengal cat'], ['cb_siam', 'シャム', 'シャム猫', 'Siamese cat', 'siamese cat']])
_ext('apose', [
  ['ap_sun', 'ひなたぼっこ', 'ひなたぼっこをしている', 'basking in the sun', 'sunbathing'], ['ap_belly', 'おなかを見せる', 'おなかを見せて寝ころんでいる', 'lying belly-up', 'belly up'],
  ['ap_peek', '箱から顔を出す', '箱から顔を出している', 'peeking out of a box', 'peeking out of box'], ['ap_wait', 'じっと見つめる', '前足をそろえてじっと見つめている', 'sitting neatly and staring intently', 'staring'],
  ['ap_carry', 'くわえて運ぶ', 'おもちゃをくわえて運んでいる', 'carrying a toy in its mouth', 'carrying toy'], ['ap_shake', 'ぶるぶるふるう', '体をぶるぶるふるっている', 'shaking water off its body', 'shaking off water']])

# ---- 乗り物 ----
_ext('veh', [
  ['vh_mono', 'モノレール', 'モノレール', 'monorail', 'monorail'], ['vh_sleeper', '寝台列車', '寝台列車', 'sleeper train', 'sleeper train'], ['vh_trolley', 'トロッコ列車', 'トロッコ列車', 'open-air sightseeing train', 'scenic train'],
  ['vh_rope', 'ロープウェイ', 'ロープウェイ', 'aerial cable car', 'ropeway'], ['vh_rick', '人力車', '人力車', 'rickshaw', 'rickshaw'], ['vh_carriage', '馬車', '馬車', 'horse-drawn carriage', 'horse carriage'],
  ['vh_yakata', '屋形船', '屋形船', 'traditional Japanese pleasure boat', 'yakatabune'], ['vh_food', 'キッチンカー', 'キッチンカー', 'food truck', 'food truck'], ['vh_kick', '電動キックボード', '電動キックボード', 'electric kick scooter', 'electric scooter'],
  ['vh_drone', 'ドローン', 'ドローン', 'drone', 'drone'], ['vh_canoe', 'カヌー', 'カヌー', 'canoe', 'canoe'], ['vh_sub', '小さな潜水艇', '小さな潜水艇', 'small submersible', 'submersible'], ['vh_tractor', 'トラクター', 'トラクター', 'tractor', 'tractor']])
_order('veh', [('車', ['vh_sedan', 'vh_suv', 'vh_sports', 'vh_kei', 'vh_wagon', 'vh_camper', 'vh_pickup', 'vh_taxi', 'vh_food']),
  ('働く車', ['vh_truck', 'vh_bus', 'vh_coach', 'vh_fire', 'vh_amb', 'vh_exc', 'vh_fork', 'vh_tractor']),
  ('鉄道', ['vh_train', 'vh_hsr', 'vh_tram', 'vh_mono', 'vh_sleeper', 'vh_trolley', 'vh_steam', 'vh_rope']),
  ('空・海', ['vh_plane', 'vh_prop', 'vh_heli', 'vh_drone', 'vh_balloon', 'vh_cruise', 'vh_fboat', 'vh_yacht', 'vh_yakata', 'vh_canoe', 'vh_sub']),
  ('小さな乗り物', ['vh_bike', 'vh_road', 'vh_moto', 'vh_scoot', 'vh_kick', 'vh_rick', 'vh_carriage']),
  ('宇宙・空想', ['vh_rocket', 'vh_ship'])])

# ---- 料理 ----
for o in _G['fdish']['opts']:
    if o[0] == 'fd_soba': o[1] = 'そば'
_ext('fdish', [
  ['fd_udon', 'うどん', 'うどん', 'a bowl of udon noodles', 'udon'], ['fd_takoyaki', 'たこ焼き', 'たこ焼き', 'takoyaki', 'takoyaki'], ['fd_okono', 'お好み焼き', 'お好み焼き', 'okonomiyaki', 'okonomiyaki'],
  ['fd_yakitori', '焼き鳥', '焼き鳥', 'yakitori skewers', 'yakitori'], ['fd_gyoza', '餃子', '焼き餃子', 'pan-fried gyoza', 'gyoza'], ['fd_karaage', 'からあげ', 'からあげ', 'Japanese fried chicken', 'karaage'],
  ['fd_omurice', 'オムライス', 'オムライス', 'omurice', 'omurice'], ['fd_hamburg', 'ハンバーグ', 'ハンバーグ', 'a Japanese hamburg steak', 'hamburg steak'], ['fd_tonkatsu', 'とんかつ', 'とんかつ', 'tonkatsu', 'tonkatsu'],
  ['fd_temaki', '手巻き寿司', '手巻き寿司', 'hand-rolled sushi', 'temaki'], ['fd_osechi', 'おせち料理', '重箱に詰めたおせち料理', 'osechi New Year dishes in a lacquered box', 'osechi'], ['fd_bbq', 'バーベキュー', 'バーベキューの肉と野菜', 'barbecue meat and vegetables', 'barbecue'],
  ['fd_breakfast', '洋風の朝ごはん', 'トーストと目玉焼きの朝ごはん', 'a breakfast of toast and fried eggs', 'breakfast'], ['fd_pancake', 'パンケーキ', 'パンケーキ', 'fluffy pancakes', 'pancakes'], ['fd_crepe', 'クレープ', 'クレープ', 'a crepe', 'crepe'],
  ['fd_donut', 'ドーナツ', 'ドーナツ', 'donuts', 'donuts'], ['fd_ice', 'アイスクリーム', 'アイスクリーム', 'ice cream', 'ice cream'], ['fd_kakigori', 'かき氷', 'かき氷', 'shaved ice', 'kakigori'],
  ['fd_dango', 'だんご', 'だんご', 'dango on skewers', 'dango'], ['fd_taiyaki', 'たい焼き', 'たい焼き', 'taiyaki', 'taiyaki'], ['fd_choco', 'チョコレート', 'チョコレート', 'chocolates', 'chocolate'],
  ['fd_bdaycake', 'バースデーケーキ', 'ろうそくを立てたバースデーケーキ', 'a birthday cake with candles', 'birthday cake'], ['fd_xmascake', 'クリスマスケーキ', 'いちごのクリスマスケーキ', 'a strawberry Christmas cake', 'christmas cake'],
  ['fd_matcha', '抹茶', '抹茶', 'a bowl of matcha', 'matcha'], ['fd_smoothie', 'スムージー', 'スムージー', 'a smoothie', 'smoothie'], ['fd_wine', 'ワイン', 'ワイン', 'a glass of wine', 'wine'], ['fd_sake', '日本酒', '日本酒', 'Japanese sake', 'sake']])
_order('fdish', [('和食', ['fd_teishoku', 'fd_sushi', 'fd_temaki', 'fd_ramen', 'fd_soba', 'fd_udon', 'fd_tempura', 'fd_fish', 'fd_nabe', 'fd_onigiri', 'fd_bento', 'fd_osechi', 'fd_curry']),
  ('軽食・家庭の味', ['fd_takoyaki', 'fd_okono', 'fd_yakitori', 'fd_gyoza', 'fd_karaage', 'fd_omurice', 'fd_hamburg', 'fd_tonkatsu', 'fd_bbq']),
  ('洋食', ['fd_pasta', 'fd_pizza', 'fd_burger', 'fd_steak', 'fd_salad', 'fd_soup', 'fd_bread', 'fd_breakfast']),
  ('甘いもの', ['fd_cake', 'fd_bdaycake', 'fd_xmascake', 'fd_pancake', 'fd_crepe', 'fd_donut', 'fd_parfait', 'fd_ice', 'fd_kakigori', 'fd_choco', 'fd_wagashi', 'fd_dango', 'fd_taiyaki', 'fd_fruit']),
  ('飲み物', ['fd_coffee', 'fd_tea', 'fd_matcha', 'fd_juice', 'fd_smoothie', 'fd_cocktail', 'fd_wine', 'fd_sake'])])
_ext('fware', [['fw_slate', '石のプレート', '黒い石のプレート', 'a black slate plate', 'slate plate'], ['fw_lacquer', '漆の器', '漆の器', 'a lacquerware bowl', 'lacquerware'], ['fw_basket', 'かご', '編んだかご', 'a woven basket', 'woven basket']])
_ext('fprops', [['fo_flower', '花をそえる', '小さな花をそえる', 'a small flower placed alongside', 'flowers'], ['fo_candle', 'キャンドル', 'キャンドルを灯す', 'a lit candle nearby', 'candle']])

# ---- 物・植物・風景・建物・空想・図解 ----
_ext('otype', [
  ['ob_cosme', '化粧品を並べる', '並べた化粧品', 'an arrangement of cosmetics', 'cosmetics flat lay'], ['ob_hand', 'ハンドメイドのアクセサリー', 'ハンドメイドのアクセサリー', 'handmade jewelry', 'handmade accessories'],
  ['ob_candle', 'キャンドル', 'キャンドル', 'a candle', 'candle'], ['ob_pen', '万年筆', '万年筆', 'a fountain pen', 'fountain pen'], ['ob_note', 'ノート', 'ノート', 'a notebook', 'notebook'], ['ob_camera', 'カメラ', 'カメラ', 'a camera', 'camera'],
  ['ob_guitar', 'ギター', 'ギター', 'a guitar', 'guitar'], ['ob_desk', '机の上（デスクまわり）', '机の上の道具', 'items on a desk', 'desk setup'], ['ob_gift', 'ギフトボックス', 'リボンをかけたギフトボックス', 'a ribboned gift box', 'gift box'],
  ['ob_letter', '手紙と封筒', '手紙と封筒', 'a letter and envelope', 'letter and envelope'], ['ob_plush', 'ぬいぐるみ', 'ぬいぐるみ', 'a plush toy', 'plush toy'], ['ob_vase', '花びん', '花びん', 'a vase', 'vase'],
  ['ob_teaset', '茶器', '急須と湯のみの茶器', 'a teapot and teacups', 'tea set'], ['ob_hat', '帽子', '帽子', 'a hat', 'hat'], ['ob_umb', '傘', '傘', 'an umbrella', 'umbrella']])
_ext('plant', [
  ['pl_cosmos', 'コスモス', 'コスモス', 'cosmos flowers', 'cosmos'], ['pl_wis', '藤', '藤の花', 'wisteria', 'wisteria'], ['pl_higan', '彼岸花', '彼岸花', 'red spider lilies', 'red spider lily'],
  ['pl_nemo', 'ネモフィラ', 'ネモフィラ', 'nemophila', 'nemophila'], ['pl_shibaz', '芝桜', '芝桜', 'moss phlox', 'moss phlox'], ['pl_daff', '水仙', '水仙', 'daffodils', 'daffodils'],
  ['pl_lily', 'ユリ', 'ユリ', 'lilies', 'lilies'], ['pl_carn', 'カーネーション', 'カーネーション', 'carnations', 'carnations'], ['pl_ginkgo', 'イチョウ', '黄色いイチョウ', 'yellow ginkgo leaves', 'ginkgo'],
  ['pl_xtree', 'もみの木（クリスマスツリー）', '飾りつけたもみの木', 'a decorated fir tree', 'christmas tree'], ['pl_succ', '多肉植物', '多肉植物', 'succulents', 'succulents'], ['pl_herb', 'ハーブ', 'ハーブの鉢', 'potted herbs', 'herbs'],
  ['pl_veg', '家庭菜園の野菜', '家庭菜園の野菜', 'home-grown vegetables', 'vegetable garden']])
_ext('terrain', [
  ['tr_fuji', '富士山', '雪をかぶった富士山', 'snow-capped Mount Fuji', 'mount fuji'], ['tr_marsh', '湿原', '広い湿原', 'a wide marshland', 'wetland'], ['tr_cave', '鍾乳洞', '鍾乳洞', 'a limestone cave', 'limestone cave'],
  ['tr_savanna', 'サバンナ', 'サバンナ', 'the savanna', 'savanna'], ['tr_jungle', 'ジャングル', 'ジャングル', 'a jungle', 'jungle'], ['tr_arctic', '北極の氷原', '北極の氷原', 'arctic ice fields', 'arctic ice'],
  ['tr_coral', 'サンゴ礁', 'サンゴ礁の海', 'a coral reef', 'coral reef'], ['tr_wheat', '麦畑', '一面の麦畑', 'golden wheat fields', 'wheat field'], ['tr_cliff', '断崖', '海に面した断崖', 'sea cliffs', 'sea cliffs']])
_ext('btype', [
  ['bt_amuse', '遊園地', '遊園地', 'an amusement park', 'amusement park'], ['bt_aqua', '水族館', '水族館の大水槽', 'a large aquarium tank', 'aquarium'], ['bt_shrine', '神社', '神社', 'a Shinto shrine', 'shinto shrine'],
  ['bt_castle', '日本の城', '日本の城', 'a Japanese castle', 'japanese castle'], ['bt_western', '洋館', 'れんがの洋館', 'a Western-style brick mansion', 'western mansion'], ['bt_euro', 'ヨーロッパの古城', 'ヨーロッパの古城', 'an old European castle', 'european castle'],
  ['bt_sento', '銭湯', '昔ながらの銭湯', 'a traditional public bathhouse', 'sento bathhouse'], ['bt_ryokan', '温泉旅館', '温泉旅館', 'a hot-spring inn', 'ryokan'], ['bt_yatai', '屋台の並ぶ通り', '屋台の並ぶ通り', 'a street lined with food stalls', 'food stalls street'],
  ['bt_night', '夜の繁華街', 'ネオンの夜の繁華街', 'a neon-lit nightlife district', 'neon night street'], ['bt_subway', '地下鉄の駅', '地下鉄の駅', 'a subway station', 'subway station'], ['bt_books', '書店', '書店', 'a bookstore', 'bookstore'],
  ['bt_bakery', 'パン屋', 'パン屋', 'a bakery', 'bakery'], ['bt_florist', '花屋', '花屋', 'a flower shop', 'flower shop'], ['bt_kominka', '古民家', '古民家', 'an old Japanese farmhouse', 'kominka'],
  ['bt_log', 'ログハウス', 'ログハウス', 'a log cabin', 'log cabin'], ['bt_treeh', 'ツリーハウス', 'ツリーハウス', 'a treehouse', 'treehouse'], ['bt_harbor', '港町', '港町', 'a harbor town', 'harbor town'],
  ['bt_bridge', '大きな橋', '大きな橋', 'a large bridge', 'bridge'], ['bt_spacebase', '宇宙基地', '宇宙基地', 'a space base', 'space base']])
_order('btype', [('仕事', ['bt_office', 'bt_meet', 'bt_class', 'bt_factory', 'bt_ware', 'bt_lab']),
  ('暮らし', ['bt_house', 'bt_living', 'bt_kitchen', 'bt_wa', 'bt_kominka', 'bt_log', 'bt_treeh']),
  ('お店・施設', ['bt_shop', 'bt_cafe', 'bt_rest', 'bt_bakery', 'bt_florist', 'bt_books', 'bt_lobby', 'bt_lib', 'bt_museum', 'bt_aqua', 'bt_amuse', 'bt_sento', 'bt_ryokan']),
  ('街・乗り場', ['bt_tower', 'bt_arcade', 'bt_yatai', 'bt_night', 'bt_town', 'bt_harbor', 'bt_bridge', 'bt_station', 'bt_subway', 'bt_airport']),
  ('歴史・空想', ['bt_temple', 'bt_shrine', 'bt_castle', 'bt_western', 'bt_euro', 'bt_future', 'bt_spacebase'])])
_ext('crtype', [
  ['cr_eastd', '東洋の龍', '空をかける東洋の龍', 'Eastern dragon', 'eastern dragon'], ['cr_kitsune', '九つの尾のきつね', '九つの尾をもつきつね', 'nine-tailed fox spirit', 'nine-tailed fox'],
  ['cr_houou', '鳳凰', '鳳凰', 'Fenghuang phoenix', 'fenghuang'], ['cr_kappa', 'かっぱ', 'かっぱ', 'kappa', 'kappa'], ['cr_famil', '魔法使いの使い魔', '黒猫のような小さな使い魔', 'small cat-like familiar', 'familiar'],
  ['cr_plushlive', '動き出したぬいぐるみ', '動き出したぬいぐるみ', 'plush toy come to life', 'living plush toy'], ['cr_cloud', '雲の生き物', '雲でできた生き物', 'creature made of clouds', 'cloud creature'],
  ['cr_crystal', '水晶の生き物', '水晶でできた生き物', 'crystal creature', 'crystal creature'], ['cr_dinobot', '恐竜ロボット', '恐竜の形のロボット', 'dinosaur robot', 'dinosaur robot'],
  ['cr_ghost', 'かわいいおばけ', 'かわいいおばけ', 'cute little ghost', 'cute ghost'], ['cr_kaiju', 'やさしい大きな怪獣', 'やさしい大きな怪獣', 'gentle giant monster', 'friendly kaiju']])
_ext('dtype', [
  ['dt_mind', 'マインドマップ', 'マインドマップ', 'a mind map', 'mind map'], ['dt_pyr', 'ピラミッドの図', 'ピラミッドの図', 'a pyramid diagram', 'pyramid diagram'], ['dt_venn', 'ベン図', 'ベン図', 'a Venn diagram', 'venn diagram'],
  ['dt_road', 'ロードマップ', 'ロードマップ', 'a roadmap diagram', 'roadmap'], ['dt_floor', '間取り図', '間取り図', 'a floor plan', 'floor plan'], ['dt_manual', '手順のイラスト（1・2・3）', '番号つきの手順のイラスト', 'a numbered step-by-step illustration', 'step by step illustration'],
  ['dt_info', 'インフォグラフィック', 'インフォグラフィック', 'an infographic', 'infographic'], ['dt_chart', 'グラフ風（数字は入れない）', '数字を入れないグラフ風の図', 'a chart-style graphic without numbers', 'chart graphic'],
  ['dt_comic4', '4コマ漫画', '4コマ漫画', 'a four-panel comic strip', '4koma comic'], ['dt_comicp', '漫画の1ページ（コマ割り）', 'コマ割りした漫画の1ページ', 'a single comic page with panels', 'comic page']])

# ---------- おすすめセット（分類つき） ----------
IMG_PRESET_CATS = [('work', '仕事・学び'), ('life', '暮らし・SNS'), ('season', '季節・お祝い'), ('create', '創作・趣味'), ('thing', '動物・物・場所')]
_PC = {'pr_kenshu': 'work', 'pr_profile': 'work', 'pr_team': 'work', 'pr_site': 'work', 'pr_ware': 'work', 'pr_product': 'work', 'pr_office': 'work', 'pr_icons': 'work',
       'pr_anime': 'create', 'pr_robot': 'create', 'pr_kimono': 'life', 'pr_night': 'life', 'pr_shiba': 'thing', 'pr_cat': 'life', 'pr_tram': 'thing', 'pr_food': 'thing', 'pr_poster': 'season'}
for _p in IMG_PRESETS: _p['c'] = _PC[_p['id']]
IMG_PRESETS += [
  # 仕事・学び
  dict(id='pr_recruit', c='work', name='採用ページの職場風景', s=dict(kind='kp', purpose='pu_recruit', ar='a169', style='s_photo', shoot='sp_snap', num='n3', rel='rl_team', age='g20b', region='rg_mix', wtheme='wt_office', expr='e_laugh', pose='p_talk', bg='b_cowork', time='t_after', light='l_win', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_nat', mood=['m_bright', 'm_warm'], real=['re_skin', 're_hand', 're_life'], avoid=['v_text', 'v_extra'])),
  dict(id='pr_meeting', c='work', name='会議で話し合う2人', s=dict(kind='kp', purpose='pu_slide', ar='a169', style='s_photo', num='n2', rel='rl_boss', age='g40', region='rg_jp', wtheme='wt_bc', scene='sc_meet', expr='e_focus', gaze='gz_other', pose='p_talk', bg='b_meet', light='l_soft', shot='c_waist', angle='v_eye', lens='z_50', dof='d_bokeh', pos='ps_side', tone='o_nat', mood=['m_pro'], real=['re_hand', 're_skin'], avoid=['v_text', 'v_extra'])),
  dict(id='pr_newhire', c='work', name='研修を受ける新入社員', s=dict(kind='kf', purpose='pu_slide', ar='a169', style='s_photo', num='n1', age='g20a', region='rg_jp', hlen='hl_m', harr='ha_low', hcol='hc_bk', wtheme='wt_suit', acc=['ac_badge'], scene='sc_train', expr='e_focus', gaze='gz_hand', pose='p_write', bg='b_class', time='t_morn', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_fresh'], real=['re_skin', 're_hand'], avoid=['v_text'])),
  dict(id='pr_remote', c='work', name='在宅で仕事', s=dict(kind='km', purpose='pu_news', ar='a32', style='s_photo', shoot='sp_snap', num='n1', age='g30', region='rg_jp', wtheme='wt_casual', top=['tp_knit'], scene='sc_remote', expr='e_focus', pose='p_pc', item=['i_cup'], bg='b_homeoffice', time='t_morn', light='l_win', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_warm', mood=['m_calm'], real=['re_life', 're_hand'])),
  dict(id='pr_onlinebg', c='work', name='オンライン会議の背景', s=dict(kind='karch', purpose='pu_onlinebg', ar='a169', style='s_photo', shoot='sp_arch', btype='bt_office', istyle='is_nat', aview='av_empty', time='t_after', light='l_win', lens='z_24', dof='d_bokeh', tone='o_nat', mood=['m_clean'], real=['re_light'], avoid=['v_text'])),
  dict(id='pr_manual', c='work', name='手順書のイラスト', s=dict(kind='kdiag', purpose='pu_doc', ar='a169', style='s_flat', dtype='dt_manual', dcol='dc_3', dline='dl_round', dtext='dx_none', tone='o_nat', mood=['m_clean']), f=dict(what='在庫を数える3つの手順')),
  dict(id='pr_infog', c='work', name='インフォグラフィック', s=dict(kind='kdiag', purpose='pu_report', ar='a34', style='s_flat', dtype='dt_info', dcol='dc_brand', dline='dl_thin', dtext='dx_head', tone='o_nat', mood=['m_pro']), f=dict(what='生成 AI を仕事で安全に使う5つのポイント', extra='色は紺と水色')),
  dict(id='pr_banner', c='work', name='商品の広告バナー', s=dict(kind='kobj', purpose='pu_ad', ar='a169', style='s_photo', shoot='sp_prod', otype='ob_hp', oplace='op_float', obg='og_paper', oshadow='os_soft', pos='ps_side', light='l_studio', ldir='ld_45', lens='z_85', dof='d_deep', tone='o_vivid', mood=['m_energy'], qual=['q_detail'], avoid=['v_text'])),
  dict(id='pr_webhero', c='work', name='Web サイトのメイン画像', s=dict(kind='kp', purpose='pu_web', ar='a219', style='s_photo', num='n2', rel='rl_cow', age='g30', region='rg_jp', wtheme='wt_smart', expr='e_smile', pose='p_walk', bg='b_city', time='t_morn', light='l_soft', shot='c_full', pos='ps_r', lens='z_50', dof='d_bokeh', tone='o_cool', mood=['m_fresh', 'm_pro'], avoid=['v_text'])),
  # 暮らし・SNS
  dict(id='pr_icon_w', c='life', name='SNS のアイコン（水彩の女性）', s=dict(kind='kf', purpose='pu_icon', ar='a11', style='s_water', num='n1', age='g20b', hlen='hl_bob', bang='bg_see', hcol='hc_br', expr='e_soft', gaze='gz_cam', bg='b_plain', light='l_soft', shot='c_bust', pos='ps_c', tone='o_pastel', mood=['m_warm'], avoid=['v_text'])),
  dict(id='pr_icon_m', c='life', name='SNS のアイコン（イラストの男性）', s=dict(kind='km', purpose='pu_icon', ar='a11', style='s_flat', num='n1', age='g30', hlen='hl_s', hstyle=['hs_mash'], hcol='hc_bk', glasses='gl_round', expr='e_smile', bg='b_plain', shot='c_bust', pos='ps_c', tone='o_earth', mood=['m_cozy'], avoid=['v_text'])),
  dict(id='pr_selfie', c='life', name='旅先の自撮り風', s=dict(kind='kf', purpose='pu_memory', ar='a916', style='s_selfie', num='n1', age='g20b', region='rg_jp', hlen='hl_l', hcol='hc_dbr', acc=['ac_straw'], wtheme='wt_resort', scene='sc_travel', expr='e_laugh', pose='p_selfie', bg='b_euro', time='t_after', weather='we_clear', light='l_soft', real=['re_phone', 're_skin', 're_glam'])),
  dict(id='pr_cafe', c='life', name='カフェの1杯（SNS）', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_coffee', fware='fw_mug', fstate=['fs_steam'], fprops=['fo_table', 'fo_window'], bg='b_cafe', time='t_morn', light='l_win', angle='v_high', lens='z_50', dof='d_f14', tone='o_film', mood=['m_cozy'], real=['re_cam'])),
  dict(id='pr_wall', c='life', name='スマホの壁紙（星空）', s=dict(kind='kland', purpose='pu_wall', ar='a916', style='s_photo', terrain='tr_mount', sky='sk_milky', time='t_night', weather='we_clear', lens='z_14', dof='d_deep', motion='mo_long', tone='o_cool', mood=['m_quiet', 'm_epic'], qual=['q_noise', 'q_grad'])),
  dict(id='pr_desk', c='life', name='デスクまわり（真上から）', s=dict(kind='kobj', purpose='pu_blog', ar='a169', style='s_photo', otype='ob_desk', oplace='op_row', obg='og_wood', oshadow='os_soft', angle='v_top', light='l_win', lens='z_35', dof='d_deep', tone='o_nat', mood=['m_clean'], real=['re_life'])),
  dict(id='pr_camp', c='life', name='キャンプの夜', s=dict(kind='kp', purpose='pu_memory', ar='a32', style='s_photo', shoot='sp_snap', num='n2', rel='rl_friend', age='g30', wtheme='wt_outdoor', scene='sc_camp', expr='e_laugh', pose='p_floor', bg='b_camp', time='t_night', light='l_bonfire', shot='c_full', lens='z_35', dof='d_bokeh', tone='o_warm', mood=['m_cozy'], real=['re_light', 're_cam'])),
  dict(id='pr_run', c='life', name='朝のランニング', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_sport', num='n1', age='g30', region='rg_jp', build='bd_ath', wtheme='wt_sport', shoes='sh_sneak', acc=['ac_swatch'], scene='sc_run', expr='e_focus', pose='p_run', bg='b_park', time='t_dawn', light='l_back', shot='c_full', angle='v_low', lens='z_85', dof='d_bokeh', motion='mo_freeze', tone='o_warm', mood=['m_fresh'], real=['re_cam'])),
  dict(id='pr_home', c='life', name='部屋でくつろぐ', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_film', num='n1', age='g30', region='rg_jp', hlen='hl_semi', hcol='hc_dbr', wtheme='wt_room', scene='sc_read', expr='e_calm', gaze='gz_hand', pose='p_relax', item=['i_book', 'i_cup'], bg='b_home', time='t_after', light='l_win', shot='c_full', lens='z_35', dof='d_bokeh', tone='o_warm', mood=['m_cozy'], real=['re_life', 're_cam'])),
  # 季節・お祝い
  dict(id='pr_nenga', c='season', name='年賀状（2027 ひつじ年）', s=dict(kind='ka', purpose='pu_nenga', ar='a23', style='s_water', anum='an1', ani='an_sheep', aage='aa_young', afur='af_fluffy', aexpr='ae_happy', anthro=['ah_hat'], event='ev_newyear', bg='b_plain', pos='ps_top', tone='o_jp', mood=['m_festive', 'm_cute'], font='ft_brush'), f=dict(text='謹賀新年 2027')),
  dict(id='pr_summer', c='season', name='暑中見舞い', s=dict(kind='kfood', purpose='pu_summer', ar='a23', style='s_water', fdish='fd_kakigori', fware='fw_glass', fstate=['fs_drop'], fprops=['fo_window'], season='se_sum', light='l_soft', pos='ps_top', tone='o_cool', mood=['m_fresh'], font='ft_min'), f=dict(text='暑中お見舞い申し上げます')),
  dict(id='pr_xmas', c='season', name='クリスマスカード', s=dict(kind='karch', purpose='pu_xmas', ar='a23', style='s_book', btype='bt_town', event='ev_xmas', season='se_win', time='t_blue', weather='we_snow', light='l_illumi', tone='o_warm', mood=['m_cozy', 'm_festive'], font='ft_script'), f=dict(text='Merry Christmas')),
  dict(id='pr_bday', c='season', name='誕生日カード', s=dict(kind='kfood', purpose='pu_bday', ar='a11', style='s_photo', fdish='fd_bdaycake', fplate='fp_color', fprops=['fo_table'], event='ev_bday', light='l_candle', dof='d_bokeh', tone='o_warm', mood=['m_festive', 'm_warm'], font='ft_pop'), f=dict(text='Happy Birthday')),
  dict(id='pr_welcome', c='season', name='結婚式のウェルカムボード', s=dict(kind='kpl', purpose='pu_wed', ar='a34', style='s_water', plant='pl_rose', pstate='ps_bouq', event='ev_wedding', bg='b_plain', pos='ps_top', tone='o_pastel', mood=['m_romance'], font='ft_script'), f=dict(text='Welcome to our wedding')),
  dict(id='pr_hanami', c='season', name='桜の下の花見', s=dict(kind='kp', purpose='pu_memory', ar='a32', style='s_photo', shoot='sp_snap', num='n3', rel='rl_friend', age='g20b', region='rg_jp', wtheme='wt_casual', scene='sc_hanami', expr='e_laugh', pose='p_floor', bg='b_sakura', event='ev_hanami', season='se_spr', weather='we_petal', light='l_komore', shot='c_full', lens='z_35', dof='d_bokeh', tone='o_pastel', mood=['m_bright'], real=['re_skin', 're_hand', 're_life'], avoid=['v_extra'])),
  dict(id='pr_yukata', c='season', name='花火大会と浴衣', s=dict(kind='kf', purpose='pu_memory', ar='a23', style='s_cine', num='n1', age='g20b', region='rg_jp', hlen='hl_l', harr='ha_updo', hacc=['hk_kan'], hcol='hc_bk', wtheme='wt_yukata', wpat='wp_wa', item=['i_uchiwa'], scene='sc_fire', expr='e_awe', gaze='gz_up', facing='fc_34', bg='b_hanabi', event='ev_hanabi', time='t_night', light='l_fire', shot='c_waist', lens='z_50', dof='d_f14', tone='o_teal', mood=['m_romance'], real=['re_skin', 're_light'])),
  dict(id='pr_halloween', c='season', name='ハロウィンのおばけ', s=dict(kind='kcr', purpose='pu_post', ar='a11', style='s_3d', crtype='cr_ghost', crmood='cm_cute', crsize='cs_palm', bg='b_plain', event='ev_halloween', time='t_night', light='l_candle', tone='o_warm', mood=['m_cute', 'm_fun'])),
  dict(id='pr_valentine', c='season', name='バレンタインのチョコ', s=dict(kind='kfood', purpose='pu_thanks', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_choco', fplate='fp_small', fware='fw_slate', fprops=['fo_flower'], event='ev_valentine', light='l_win', angle='v_high', lens='z_macro', dof='d_bokeh', tone='o_warm', mood=['m_romance'])),
  dict(id='pr_thanks', c='season', name='お礼のカード（花）', s=dict(kind='kpl', purpose='pu_thanks', ar='a23', style='s_water', plant='pl_carn', pstate='ps_bouq', event='ev_thanks', bg='b_plain', pos='ps_top', tone='o_pastel', mood=['m_warm'], font='ft_cute'), f=dict(text='ありがとう')),
  # 創作・趣味
  dict(id='pr_cover_f', c='create', name='小説の表紙（ファンタジー）', s=dict(kind='kcr', purpose='pu_cover', ar='a23', style='s_oil', crtype='cr_eastd', crmood='cm_myst', crsize='cs_giant', bg='b_clouds', time='t_blue', weather='we_fog', light='l_back', pos='ps_c', tone='o_jp', mood=['m_epic', 'm_myst'], qual=['q_detail'], avoid=['v_text'])),
  dict(id='pr_cover_m', c='create', name='小説の表紙（ミステリー）', s=dict(kind='karch', purpose='pu_cover', ar='a23', style='s_film', btype='bt_western', aview='av_empty', time='t_night', weather='we_fog', light='l_moon', pos='ps_c', tone='o_low', mood=['m_tense', 'm_myst'], avoid=['v_text'])),
  dict(id='pr_cover_e', c='create', name='エッセイの表紙（やさしい絵）', s=dict(kind='kobj', purpose='pu_cover', ar='a23', style='s_gouache', otype='ob_teaset', oplace='op_stand', obg='og_cloth', light='l_win', pos='ps_c', tone='o_earth', mood=['m_quiet', 'm_cozy'], avoid=['v_text'])),
  dict(id='pr_illust', c='create', name='小説の挿絵（白黒）', s=dict(kind='km', purpose='pu_illust', ar='a34', style='s_pencil', num='n1', age='g20b', hlen='hl_m', hcol='hc_bk', wtheme='wt_edo', expr='e_serious', gaze='gz_far', pose='p_walk', bg='b_forest', weather='we_fog', light='l_komore', shot='c_full', tone='o_mono', mood=['m_tense'])),
  dict(id='pr_char_m', c='create', name='男性キャラクターの設定画', s=dict(kind='km', purpose='pu_chara', ar='a169', style='s_anime', num='n1', age='g20b', prop='pr7', build='bd_toned', eye='ey_almond', eyecol='ec_gy', hlen='hl_s', hstyle=['hs_wolf'], hcol='hc_sv', wtheme='wt_fantasy', outer='ot_cape', shoes='sh_boots', wcol=['wc_nv', 'wc_wh'], expr='e_conf', pose='p_stand', bg='b_plain', light='l_soft', sheet='sh_turn', qual=['q_line'], avoid=['v_text'])),
  dict(id='pr_char_o', c='create', name='キャラクターの服の設定画', s=dict(kind='kf', purpose='pu_chara', ar='a169', style='s_anime', num='n1', age='g20a', prop='pr7', eye='ey_round', hlen='hl_l', harr='ha_pony', hcol='hc_dbr', expr='e_smile', pose='p_stand', bg='b_plain', light='l_soft', sheet='sh_outfit', qual=['q_line'], avoid=['v_text'])),
  dict(id='pr_picbook', c='create', name='絵本の1ページ', s=dict(kind='ka', purpose='pu_book', ar='a43', style='s_book', anum='an2', ani='an_rab', aage='aa_young', apose='ap_play', anthro=['ah_cloth', 'ah_stand'], bg='b_forest', season='se_aut', light='l_komore', tone='o_warm', mood=['m_cozy', 'm_fun'])),
  dict(id='pr_sticker', c='create', name='ステッカー（ねこ）', s=dict(kind='ka', purpose='pu_sticker', ar='a11', style='s_sticker', anum='an1', ani='an_cat', catb='cb_hachi', apose='ap_wait', aexpr='ae_curious', bg='b_studio', pos='ps_c', tone='o_vivid', mood=['m_cute'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pr_goods', c='create', name='T シャツの柄', s=dict(kind='kpl', purpose='pu_goods', ar='a11', style='s_lino', plant='pl_ginkgo', bg='b_studio', pos='ps_c', tone='o_jp', mood=['m_cool'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pr_pixel', c='create', name='ゲームの素材（ドット絵）', s=dict(kind='kcr', purpose='pu_game', ar='a11', style='s_pixel', crtype='cr_slime', crmood='cm_cute', crsize='cs_palm', bg='b_studio', tone='o_vivid', mood=['m_fun'])),
  dict(id='pr_logo', c='create', name='ロゴの案', s=dict(kind='kdiag', purpose='pu_logo', ar='a11', style='s_flat', dtype='dt_picto', dcol='dc_2', dline='dl_round', dtext='dx_none', tone='o_nat', mood=['m_clean']), f=dict(what='「学び」と「AI」を組み合わせたマーク')),
  dict(id='pr_comic4', c='create', name='4コマ漫画', s=dict(kind='kdiag', purpose='pu_post', ar='a916', style='s_manga', dtype='dt_comic4', dline='dl_thick', dtext='dx_none', mood=['m_fun']), f=dict(what='新人が AI に質問して、答えを確かめるまで')),
  dict(id='pr_figure', c='create', name='自分のキャラクターをフィギュアに', s=dict(kind='kf', purpose='pu_chara', ar='a45', style='s_fig', num='n1', prop='pr3', hlen='hl_bob', hcol='hc_pink', wtheme='wt_street', expr='e_smile', pose='p_stand', bg='b_window', light='l_win', lens='z_macro', dof='d_bokeh', tone='o_nat', mood=['m_cute'])),
  dict(id='pr_town', c='create', name='水彩の街並みスケッチ', s=dict(kind='karch', purpose='pu_room', ar='a32', style='s_water', btype='bt_town', aview='av_busy', season='se_esu', time='t_morn', light='l_soft', tone='o_pastel', mood=['m_calm'])),
  # 動物・物・場所
  dict(id='pr_petoil', c='thing', name='ペットの肖像画（油絵）', s=dict(kind='ka', purpose='pu_petmemo', ar='a34', style='s_oil', anum='an1', ani='an_dog', dogb='db_golden', aage='aa_adult', apose='ap_sit', aexpr='ae_proud', bg='b_plain', light='l_win', ldir='ld_45', shot='c_close', pos='ps_c', tone='o_warm', mood=['m_calm'])),
  dict(id='pr_catbox', c='thing', name='箱から顔を出す猫', s=dict(kind='ka', purpose='pu_post', ar='a45', style='s_photo', anum='an1', ani='an_cat', catb='cb_shirokuro', aage='aa_young', apose='ap_peek', aexpr='ae_curious', bg='b_home', time='t_after', light='l_win', shot='c_close', lens='z_50', dof='d_f14', tone='o_warm', real=['re_cam', 're_life'])),
  dict(id='pr_jelly', c='thing', name='水族館のクラゲ', s=dict(kind='ka', purpose='pu_wall', ar='a916', style='s_photo', anum='anm', ani='an_jelly', bg='b_aqua', light='l_spot', lens='z_50', dof='d_bokeh', tone='o_cool', mood=['m_dreamy', 'm_quiet'], qual=['q_noise'])),
  dict(id='pr_car', c='thing', name='車の広告写真', s=dict(kind='kv', purpose='pu_ad', ar='a219', style='s_photo', vera='ve_mod', veh='vh_suv', vcol=['vc_sv'], vfin='vf_metal', vhmove='vm_fast', vview='vw_34', bg='b_road', time='t_gold', light='l_back', lens='z_50', motion='mo_pan', tone='o_warm', mood=['m_energy'], avoid=['v_text'])),
  dict(id='pr_trainsnow', c='thing', name='雪の中を走る列車', s=dict(kind='kv', purpose='pu_pcwall', ar='a169', style='s_photo', vera='ve_mod', veh='vh_trolley', vcol=['vc_rd'], vstate=['vs_snow', 'vs_light'], vhmove='vm_slow', vview='vw_side', bg='b_snow', weather='we_snow', time='t_blue', lens='z_200', tone='o_cool', mood=['m_quiet'])),
  dict(id='pr_ramen', c='thing', name='湯気の立つラーメン', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_ramen', fplate='fp_home', fstate=['fs_steam', 'fs_gloss'], fprops=['fo_chop'], bg='b_shop', light='l_warm', ldir='ld_back', angle='v_high', lens='z_50', dof='d_bokeh', tone='o_warm', real=['re_cam'])),
  dict(id='pr_sweets', c='thing', name='カフェのパンケーキ', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_pancake', fplate='fp_fine', fware='fw_white', fstate=['fs_sauce'], fprops=['fo_flower'], bg='b_cafe', light='l_win', angle='v_high', lens='z_85', dof='d_f14', tone='o_pastel', mood=['m_cute'])),
  dict(id='pr_flower', c='thing', name='朝露の花（接写）', s=dict(kind='kpl', purpose='pu_pcwall', ar='a169', style='s_photo', shoot='sp_macro', plant='pl_rose', pstate='ps_dew', bg='b_yard', time='t_morn', light='l_back', lens='z_macro', dof='d_f14', tone='o_nat', mood=['m_fresh'], qual=['q_detail'])),
  dict(id='pr_fuji', c='thing', name='富士山と桜', s=dict(kind='kland', purpose='pu_pcwall', ar='a169', style='s_photo', terrain='tr_fuji', sky='sk_blue', season='se_spr', time='t_morn', weather='we_clear', light='l_soft', lens='z_35', dof='d_deep', pos='ps_lead', tone='o_nat', mood=['m_fresh']), f=dict(extra='手前に満開の桜の枝')),
  dict(id='pr_ryokan', c='thing', name='温泉旅館の和室', s=dict(kind='karch', purpose='pu_post', ar='a32', style='s_photo', shoot='sp_arch', btype='bt_ryokan', istyle='is_wamod', aview='av_window', season='se_aut', time='t_gold', light='l_win', lens='z_24', dof='d_deep', tone='o_warm', mood=['m_calm'], real=['re_light'])),
]

# ================= 動画の拡充 =================
_V = {g['k']: g for g in VID}
def _vext(k, opts):
    ids = {o[0] for o in _V[k]['opts']}
    for o in opts:
        assert o[0] not in ids, (k, o[0]); ids.add(o[0])
    _V[k]['opts'] += opts
VID.insert(0, dict(k='vpurpose', t='用途', one=True, opts=[
  ['vu_open', '研修・発表のオープニング', '研修や発表のはじめに流す動画', 'An opening clip for a training session or presentation.'],
  ['vu_intro', '会社・仕事の紹介', '会社や仕事を紹介する動画', 'A video introducing a company or a job.'],
  ['vu_product', '商品の紹介', '商品の魅力を伝える紹介動画', 'A product showcase video.'],
  ['vu_howto', '手順の説明', '手順を分かりやすく説明する動画', 'A clear how-to explainer video.'],
  ['vu_ad', '広告', '短い広告の動画', 'A short advertising spot.'],
  ['vu_sns', 'SNS の縦動画', 'SNS に投稿する縦長の短い動画', 'A short vertical social media video.'],
  ['vu_memory', '思い出の動画', '旅行や休日の思い出の動画', 'A video capturing memories from a trip or a day off.'],
  ['vu_pet', 'ペットの動画', 'ペットのかわいい瞬間の動画', 'A video of a pet’s adorable moment.'],
  ['vu_greet', '季節のあいさつ', '新年やクリスマスなど、季節のあいさつの動画', 'A seasonal greeting video, such as for New Year or Christmas.'],
  ['vu_celebrate', 'お祝い（誕生日・結婚式）', '誕生日や結婚式を祝う動画', 'A celebration video for a birthday or wedding.'],
  ['vu_mv', '音楽に合わせた映像', '音楽に合わせて流す映像', 'Visuals to accompany music.'],
  ['vu_story', '物語のワンシーン', '小説やゲームの世界を見せる物語のワンシーン', 'A cinematic story scene from a novel or game world.'],
  ['vu_bg', '動く背景・壁紙', 'くり返し流せる、動く背景の映像', 'A calm moving background that can loop.']]))
_V = {g['k']: g for g in VID}
_vext('vstyle', [
  ['vs_trailer', '映画の予告編風', '映画の予告編のような映像', 'A movie-trailer-style video'], ['vs_wed', '結婚式のムービー風', '結婚式のムービーのような、やわらかな映像', 'A soft, romantic wedding-film-style video'],
  ['vs_cook', '料理動画（手元を真上から）', '手元を真上から撮った料理動画', 'An overhead hands-only cooking video'], ['vs_room', 'ルームツアー', '部屋を案内するルームツアーの映像', 'A room-tour video'],
  ['vs_slow', 'ていねいな暮らし', 'ていねいな暮らしを映した、しずかな映像', 'A calm slow-living lifestyle video'], ['vs_asmr', '音を楽しむ（ASMR）', '小さな音まで楽しめる ASMR のような映像', 'An ASMR-style video focused on gentle sounds'],
  ['vs_dance', 'ダンス動画', 'ダンス動画', 'A dance video'], ['vs_drone', '空撮の風景', 'ドローンで撮った空撮の風景映像', 'An aerial drone landscape video']])
_vext('mvp', [
  ['mp_selfie', '自撮りしながら話す', 'スマホで自撮りしながら話す', 'talks while filming a selfie'], ['mp_toast', '乾杯する', 'グラスで乾杯する', 'raises a glass in a toast'],
  ['mp_candle', 'ろうそくを吹き消す', 'ケーキのろうそくを吹き消す', 'blows out the candles on a cake'], ['mp_hug', 'ハグする', 'やさしくハグする', 'shares a warm hug'],
  ['mp_jump', 'ジャンプする', '元気にジャンプする', 'jumps for joy'], ['mp_spin', 'くるりと回る', 'くるりと回る', 'twirls around'], ['mp_lookup', '空を見上げる', '空を見上げる', 'looks up at the sky'],
  ['mp_eat', '食べる', 'おいしそうに食べる', 'takes a delicious bite'], ['mp_page', 'ページをめくる', '本のページをめくる', 'turns the page of a book'], ['mp_umb', '傘を開く', '傘を開く', 'opens an umbrella'],
  ['mp_bow', 'おじぎする', 'ていねいにおじぎする', 'bows politely'], ['mp_point', '指さす', '何かを指さす', 'points at something']])
_vext('mva', [['ma_peek', '箱から顔を出す', '箱からひょっこり顔を出す', 'peeks out of a box'], ['ma_shake', 'ぶるぶるふるう', '体をぶるぶるふるう', 'shakes off water'],
  ['ma_roll', 'ごろんと転がる', 'ごろんと転がる', 'rolls over'], ['ma_chase', '追いかけっこ', '追いかけっこをする', 'plays chase'], ['ma_stretch', 'のびをする', 'ぐっとのびをする', 'stretches']])
_vext('vamb', [['va_fes', '祭りのにぎわい', '祭りのにぎわい', 'festival crowd'], ['va_hanabi', '花火の音', '花火の音', 'fireworks booming'], ['va_bonfire', 'たき火', 'たき火のはぜる音', 'a crackling campfire'],
  ['va_snow', '雪を踏む音', '雪を踏む音', 'footsteps crunching on snow'], ['va_furin', '風鈴', '風鈴の音', 'wind chimes'], ['va_cicada', 'セミの声', 'セミの声', 'cicadas'],
  ['va_bellt', '鐘の音', '鐘の音', 'temple bells'], ['va_clap', '拍手', '拍手', 'applause'], ['va_cafe', 'カフェのざわめき', 'カフェのざわめき', 'cafe chatter'], ['va_kitchen', '料理の音', 'じゅうじゅうと焼く料理の音', 'sizzling cooking sounds']])
_vext('vmusic', [['vu_cel', '祝福の明るい曲', '祝福の明るい曲', 'joyful celebratory music'], ['vu_xmas', 'クリスマスの曲', '鈴の鳴るクリスマスの曲', 'festive Christmas music with sleigh bells'],
  ['vu_bayashi', '祭りばやし', '祭りばやし', 'Japanese festival music with flutes and drums'], ['vu_rock', 'ロック', 'ロック', 'energetic rock music'], ['vu_hiphop', 'ヒップホップ', 'ヒップホップのビート', 'a hip-hop beat'],
  ['vu_bossa', 'ボサノバ', 'ボサノバ', 'relaxed bossa nova'], ['vu_chip', 'ゲーム風（チップチューン）', 'ゲーム風のピコピコ音', 'retro chiptune music'], ['vu_trailer', '予告編のような曲', '予告編のような盛り上がる曲', 'a building cinematic trailer score']])
VID_STEPS[0][2].insert(0, 'vpurpose')
VID_STEPS[3][2].insert(VID_STEPS[3][2].index('season'), 'event')

VID_PRESET_CATS = IMG_PRESET_CATS
VID_PRESETS = [
  dict(id='vp_open', c='work', name='研修のオープニング', s=dict(kind='kp', vpurpose='vu_open', vstyle='vs_cine', bg='b_class', vshot='vh_wide', vmove='vm_dolly', vcamspd='vc_slow', light='l_win', time='t_morn', mood=['m_pro', 'm_fresh'], vaudio=['vo_narr', 'vo_music'], vmusic='vu_piano', vvoice='vv_calm', vratio='vr_169', vlen='vd_8', vreal=['vr_phys', 'vr_flick'], vavoid=['vx_text']), f=dict(vnarr='ようこそ。今日から、いっしょに学びましょう。')),
  dict(id='vp_intro', c='work', name='オフィスの1日（会社の紹介）', s=dict(kind='kp', vpurpose='vu_intro', vstyle='vs_doc', num='n3', wtheme='wt_office', mvp=['mp_talk', 'mp_laugh'], bg='b_office', vshot='vh_med', vmove='vm_hand', vcut='ct_three', light='l_soft', mood=['m_bright', 'm_warm'], vaudio=['vo_amb', 'vo_music'], vamb=['va_office'], vmusic='vu_guitar', vratio='vr_169', vlen='vd_15', vreal=['vr_same', 'vr_phys'], vavoid=['vx_text'])),
  dict(id='vp_factory', c='work', name='工場の工程の紹介', s=dict(kind='km', vpurpose='vu_intro', vstyle='vs_doc', job='jb_factory', mvp=['mp_check'], bg='b_factory', vshot='vh_med', vmove='vm_truck', vcamspd='vc_slow', vlens='vl_bokeh', light='l_soft', tone='o_cool', vaudio=['vo_amb'], vamb=['va_factory'], vratio='vr_169', vlen='vd_8', vreal=['vr_hand', 'vr_phys'])),
  dict(id='vp_product', c='work', name='商品の紹介（ゆっくり回る）', s=dict(kind='kobj', vpurpose='vu_product', vstyle='vs_cm', otype='ob_watch', mvobj=['mo_rot', 'mo_light'], vshot='vh_ecu', vmove='vm_orbit', vcamspd='vc_slow', vlens='vl_macro', light='l_studio', mood=['m_lux'], vaudio=['vo_music'], vmusic='vu_amb', vratio='vr_169', vlen='vd_8', vreal=['vr_flick', 'vr_light'], vavoid=['vx_text', 'vx_logo'])),
  dict(id='vp_howto', c='work', name='手順の説明アニメ', s=dict(kind='kdiag', vpurpose='vu_howto', vstyle='vs_explain', dtype='dt_flow', mvdiag=['md_appear', 'md_arrow'], vmove='vm_static', vcut='ct_one', vaudio=['vo_narr', 'vo_music'], vmusic='vu_lofi', vvoice='vv_crisp', vratio='vr_169', vlen='vd_10', vreal=['vr_text']), f=dict(vsubj='注文から出荷までの4つの手順', vnarr='注文を受けたら、在庫を確かめて、出荷します。')),
  dict(id='vp_ad', c='work', name='短い広告（料理）', s=dict(kind='kfood', vpurpose='vu_ad', vstyle='vs_cm', fdish='fd_burger', mvfood=['mf_melt'], vshot='vh_ecu', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_studio', tone='o_warm', vpace='vp_slowmo', vaudio=['vo_sfx', 'vo_music'], vmusic='vu_pop', vratio='vr_916', vlen='vd_6', vreal=['vr_phys'], vavoid=['vx_text', 'vx_logo'])),
  dict(id='vp_cafe', c='life', name='SNS のカフェ縦動画', s=dict(kind='kfood', vpurpose='vu_sns', vstyle='vs_sns', fdish='fd_coffee', mvfood=['mf_pour', 'mf_steam'], bg='b_cafe', vshot='vh_ecu', vmove='vm_hand', vlens='vl_bokeh', light='l_win', tone='o_film', mood=['m_cozy'], vaudio=['vo_amb', 'vo_music'], vamb=['va_cafe'], vmusic='vu_lofi', vratio='vr_916', vlen='vd_8', vreal=['vr_phys', 'vr_cam'])),
  dict(id='vp_travel', c='life', name='旅行の思い出（vlog）', s=dict(kind='kf', vpurpose='vu_memory', vstyle='vs_vlog', age='g20b', region='rg_jp', wtheme='wt_resort', mvp=['mp_selfie', 'mp_laugh'], bg='b_euro', time='t_after', weather='we_clear', vshot='vh_med', vmove='vm_hand', vcut='ct_two', light='l_soft', mood=['m_bright'], vaudio=['vo_line', 'vo_amb'], vamb=['va_city'], vvoice='vv_bright', vratio='vr_916', vlen='vd_10', vreal=['vr_same', 'vr_lip', 'vr_cam']), f=dict(vline='見て、この街並み！')),
  dict(id='vp_pet', c='life', name='ペットのかわいい瞬間', s=dict(kind='ka', vpurpose='vu_pet', vstyle='vs_real', ani='an_dog', dogb='db_shiba', mva=['ma_tilt', 'ma_tail'], bg='b_home', vshot='vh_med', vangle='va_ground', vmove='vm_static', vlens='vl_bokeh', light='l_win', mood=['m_cute'], vaudio=['vo_amb'], vratio='vr_916', vlen='vd_6', vreal=['vr_phys', 'vr_blur'])),
  dict(id='vp_cook', c='life', name='料理の手元動画', s=dict(kind='kfood', vpurpose='vu_howto', vstyle='vs_cook', fdish='fd_omurice', mvfood=['mf_sauce', 'mf_steam'], vshot='vh_ecu', vangle='va_top', vmove='vm_static', light='l_soft', tone='o_warm', vaudio=['vo_amb', 'vo_music'], vamb=['va_kitchen'], vmusic='vu_bossa', vratio='vr_916', vlen='vd_10', vreal=['vr_hand', 'vr_phys'])),
  dict(id='vp_morning', c='life', name='朝のルーティン', s=dict(kind='kf', vpurpose='vu_sns', vstyle='vs_slow', age='g30', wtheme='wt_room', mvp=['mp_drink', 'mp_look'], bg='b_window', time='t_morn', vshot='vh_med', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_win', tone='o_film', mood=['m_quiet'], vpace='vp_slow', vaudio=['vo_amb', 'vo_music'], vamb=['va_bird'], vmusic='vu_piano', vratio='vr_916', vlen='vd_10', vreal=['vr_same', 'vr_cam'])),
  dict(id='vp_camp', c='life', name='キャンプのたき火', s=dict(kind='kp', vpurpose='vu_memory', vstyle='vs_cine', num='n2', mvp=['mp_laugh', 'mp_drink'], bg='b_camp', time='t_night', vshot='vh_two', vmove='vm_arc', vcamspd='vc_slow', light='l_bonfire', tone='o_warm', mood=['m_cozy'], vaudio=['vo_amb'], vamb=['va_bonfire', 'va_bug'], vratio='vr_169', vlen='vd_8', vreal=['vr_light', 'vr_phys'])),
  dict(id='vp_bday', c='season', name='誕生日のお祝い', s=dict(kind='kp', vpurpose='vu_celebrate', vstyle='vs_real', num='n3', mvp=['mp_candle', 'mp_clap'], bg='b_dining', event='ev_bday', time='t_night', vshot='vh_med', vmove='vm_dolly', light='l_candle', tone='o_warm', mood=['m_festive', 'm_warm'], vaudio=['vo_amb', 'vo_music'], vamb=['va_clap'], vmusic='vu_cel', vratio='vr_169', vlen='vd_8', vreal=['vr_same', 'vr_light'])),
  dict(id='vp_wedding', c='season', name='結婚式のオープニング', s=dict(kind='kpl', vpurpose='vu_celebrate', vstyle='vs_wed', plant='pl_rose', mvpl=['mpl_fall'], bg='b_chapel', event='ev_wedding', vshot='vh_ecu', vmove='vm_crane', vcamspd='vc_slow', vlens='vl_bokeh', light='l_back', tone='o_pastel', mood=['m_romance'], vpace='vp_slowmo', vaudio=['vo_music'], vmusic='vu_orch', vratio='vr_169', vlen='vd_10', vreal=['vr_flick']), f=dict(vextra='最後の2秒は、ふたりの名前を入れる余白のために静止')),
  dict(id='vp_newyear', c='season', name='新年のあいさつ', s=dict(kind='ka', vpurpose='vu_greet', vstyle='vs_3d', ani='an_sheep', aage='aa_young', mva=['ma_jump'], bg='b_plain', event='ev_newyear', vshot='vh_full', vmove='vm_static', light='l_soft', tone='o_jp', mood=['m_festive', 'm_cute'], vaudio=['vo_music'], vmusic='vu_bayashi', vratio='vr_916', vlen='vd_6', vreal=['vr_flick'], vavoid=['vx_text'])),
  dict(id='vp_xmas', c='season', name='クリスマスの街', s=dict(kind='karch', vpurpose='vu_greet', vstyle='vs_cine', btype='bt_town', mvarch=['mar_people', 'mar_light'], event='ev_xmas', weather='we_snow', time='t_blue', vshot='vh_wide', vmove='vm_crane', vcamspd='vc_slow', light='l_illumi', tone='o_warm', mood=['m_cozy', 'm_festive'], vaudio=['vo_amb', 'vo_music'], vamb=['va_bellt'], vmusic='vu_xmas', vratio='vr_169', vlen='vd_10', vreal=['vr_flick', 'vr_light'])),
  dict(id='vp_hanabi', c='season', name='花火大会', s=dict(kind='kland', vpurpose='vu_memory', vstyle='vs_real', terrain='tr_river', event='ev_hanabi', time='t_night', vshot='vh_wide', vmove='vm_static', light='l_fire', tone='o_vivid', mood=['m_festive'], vaudio=['vo_amb'], vamb=['va_hanabi', 'va_fes'], vratio='vr_169', vlen='vd_8', vreal=['vr_flick'])),
  dict(id='vp_dragon', c='create', name='物語のワンシーン（ドラゴン）', s=dict(kind='kcr', vpurpose='vu_story', vstyle='vs_cine', crtype='cr_eastd', mvcr=['mc_wing', 'mc_glow'], bg='b_clouds', weather='we_fog', time='t_blue', vshot='vh_wide', vangle='va_low', vmove='vm_crane', vcamspd='vc_slow', vlens='vl_ana', light='l_back', tone='o_teal', mood=['m_epic', 'm_myst'], vaudio=['vo_sfx', 'vo_music'], vmusic='vu_trailer', vratio='vr_169', vlen='vd_10', vreal=['vr_phys', 'vr_flick'], vavoid=['vx_text'])),
  dict(id='vp_trailer', c='create', name='予告編風（ミステリー）', s=dict(kind='karch', vpurpose='vu_story', vstyle='vs_trailer', btype='bt_western', mvarch=['mar_light'], weather='we_fog', time='t_night', vshot='vh_wide', vmove='vm_dolly', vcamspd='vc_slow', vcut='ct_three', light='l_moon', tone='o_low', mood=['m_tense'], vaudio=['vo_sfx', 'vo_music', 'vo_narr'], vmusic='vu_trailer', vvoice='vv_whisper', vratio='vr_169', vlen='vd_15', vreal=['vr_flick']), f=dict(vnarr='その夜、屋敷の明かりが、ひとつずつ消えていった。')),
  dict(id='vp_mv', c='create', name='ミュージックビデオ風（夜の街）', s=dict(kind='km', vpurpose='vu_mv', vstyle='vs_mv', age='g20b', wtheme='wt_mode', mvp=['mp_walk', 'mp_turn'], bg='b_city', time='t_night', weather='we_after', vshot='vh_med', vmove='vm_lead', vlens='vl_ana', light='l_neon', tone='o_teal', mood=['m_cool'], vpace='vp_slowmo', vaudio=['vo_music'], vmusic='vu_elec', vratio='vr_916', vlen='vd_10', vreal=['vr_same', 'vr_blur'])),
  dict(id='vp_anime', c='create', name='アニメのワンシーン', s=dict(kind='kf', vpurpose='vu_story', vstyle='vs_anime', age='g20a', hlen='hl_l', hcol='hc_dbr', mvp=['mp_turn', 'mp_laugh'], bg='b_sakura', weather='we_petal', season='se_spr', vshot='vh_med', vmove='vm_arc', vcamspd='vc_slow', light='l_back', tone='o_pastel', mood=['m_fresh'], vaudio=['vo_amb', 'vo_music'], vamb=['va_wind'], vmusic='vu_piano', vratio='vr_169', vlen='vd_8', vreal=['vr_same'])),
  dict(id='vp_lapse', c='thing', name='風景のタイムラプス', s=dict(kind='kland', vpurpose='vu_bg', vstyle='vs_real', terrain='tr_cloud', mvland=['ml_cloud', 'ml_sun'], vshot='vh_wide', vmove='vm_static', tone='o_warm', mood=['m_epic'], vpace='vp_lapse', vaudio=['vo_music'], vmusic='vu_amb', vratio='vr_169', vlen='vd_10', vreal=['vr_flick'], vavoid=['vx_text'])),
  dict(id='vp_drone', c='thing', name='空撮（海辺の町）', s=dict(kind='karch', vpurpose='vu_intro', vstyle='vs_drone', btype='bt_harbor', mvarch=['mar_people'], time='t_gold', vshot='vh_wide', vangle='va_high', vmove='vm_drone', vcamspd='vc_slow', light='l_sunset', tone='o_warm', mood=['m_calm'], vaudio=['vo_music'], vmusic='vu_orch', vratio='vr_169', vlen='vd_10', vreal=['vr_flick', 'vr_phys'])),
  dict(id='vp_train', c='thing', name='雪の中を走る列車', s=dict(kind='kv', vpurpose='vu_bg', vstyle='vs_cine', veh='vh_trolley', vcol=['vc_rd'], mvv=['mv_pass'], bg='b_snow', weather='we_snow', vshot='vh_wide', vmove='vm_truck', vcamspd='vc_slow', vlens='vl_tele', tone='o_cool', mood=['m_quiet'], vaudio=['vo_amb'], vamb=['va_train', 'va_wind'], vratio='vr_169', vlen='vd_8', vreal=['vr_phys'])),
  dict(id='vp_photo', c='thing', name='写真を動かす（風景）', how='i2v', s=dict(kind='kland', vpurpose='vu_memory', mvland=['ml_cloud', 'ml_tree', 'ml_water'], vmove='vm_dolly', vcamspd='vc_slow', vaudio=['vo_amb'], vamb=['va_bird', 'va_wind'], vratio='vr_169', vlen='vd_6', vreal=['vr_phys', 'vr_flick'])),
]


# ================= 拡充（2026-12-30 第3版：SFW の範囲で、さらに細かく） =================
_G = {g['k']: g for g in IMG}
def _fo(k, ids): _G[k]['fo'] = _G[k].get('fo', []) + ids
def _mo(k, ids): _G[k]['mo'] = _G[k].get('mo', []) + ids
def _insert_after(step, after, keys):
    for st in IMG_STEPS:
        if st[0] == step:
            i = st[2].index(after) + 1
            for j, k in enumerate(keys): st[2].insert(i + j, k)
def _new(group): IMG.append(group); _G[group['k']] = group

# ---- 新しい項目 ----
_new(dict(k='shoulder', t='肩と体の線', on=P, sec='body', kp='body', opts=[
  ['sd_wide', '肩幅が広い', '肩幅が広い', 'broad shoulders', 'broad shoulders'], ['sd_narrow', '肩幅がせまい', '肩幅がせまい', 'narrow shoulders', 'narrow shoulders'],
  ['sd_slope', 'なで肩', 'なで肩', 'sloping shoulders', 'sloped shoulders'], ['sd_square', 'いかり肩', 'いかり肩', 'square shoulders', 'square shoulders'],
  ['sd_neck', '首がすっと長い', '首がすっと長い', 'a long, graceful neck', 'long neck'], ['sd_limbs', '手足が長い', '手足が長い', 'long arms and legs', 'long limbs'],
  ['sd_hands', '大きな手', '大きな手', 'large hands', 'large hands'], ['sd_petite', '小さな手', 'ほっそりした小さな手', 'small, slender hands', 'small hands']]))
_insert_after('who', 'build', ['shoulder'])
_new(dict(k='nail', t='ネイル', one=True, on=['kf', 'kp'], sec='look', opts=[
  ['nl_short', 'ネイルなし（短く整えた爪）', '短く整えた素の爪', 'short, neatly trimmed natural nails', 'short natural nails'],
  ['nl_clear', 'つやだけ', 'つやだけのクリアネイル', 'clear glossy nails', 'clear nail polish'], ['nl_beige', 'ベージュ', 'ベージュのネイル', 'beige nails', 'beige nails'],
  ['nl_pink', 'ピンク', 'うすいピンクのネイル', 'pale pink nails', 'pink nails'], ['nl_red', '赤', '赤いネイル', 'red nails', 'red nails'],
  ['nl_navy', '紺', '紺のネイル', 'navy nails', 'navy nails'], ['nl_french', 'フレンチ', '先だけ白いフレンチネイル', 'French-tip nails', 'french nails'],
  ['nl_glitter', 'ラメ', 'ラメの入ったネイル', 'glittery nails', 'glitter nails'], ['nl_wa', '和柄', '和柄のネイル', 'nails with a Japanese pattern', 'japanese pattern nails']]))
_insert_after('look', 'skin', ['nail'])
_new(dict(k='aacc', t='動物の身につけるもの', on=['ka'], sec='ani', opts=[
  ['aa_collar', '首輪', '首輪をつけている', 'wearing a collar', 'collar'], ['aa_bandana', 'バンダナ', '首にバンダナを巻いている', 'wearing a bandana around the neck', 'bandana'],
  ['aa_ribbon', 'リボン', '頭に小さなリボン', 'a small ribbon on its head', 'ribbon'], ['aa_bell', '鈴', '首に小さな鈴', 'a little bell on its collar', 'bell collar'],
  ['aa_sweater', 'セーター', '小さなセーターを着ている', 'wearing a little sweater', 'pet sweater'], ['aa_harness', 'ハーネス', 'ハーネスをつけている', 'wearing a harness', 'harness'],
  ['aa_raincoat', 'レインコート', '小さなレインコートを着ている', 'wearing a small raincoat', 'pet raincoat'], ['aa_crown', '花冠', '花冠をのせている', 'wearing a flower crown', 'flower crown']]))
_insert_after('ani', 'anthro', ['aacc'])
_new(dict(k='era', t='時代の雰囲気', one=True, sec='color', own=True, jp='時代の雰囲気は、', ep='Era', opts=[
  ['er_heian', '平安', '平安時代', 'the Heian period of Japan', 'heian period'], ['er_edo', '江戸', '江戸時代', 'the Edo period of Japan', 'edo period'],
  ['er_meiji', '明治', '明治時代', 'the Meiji era of Japan', 'meiji era'], ['er_taisho', '大正ロマン', '大正ロマン', 'Taisho-era romanticism', 'taisho roman'],
  ['er_showa', '昭和レトロ', '昭和レトロ', 'nostalgic Showa-era Japan', 'showa retro'], ['er_1920', '1920年代', '1920年代', 'the 1920s', '1920s'],
  ['er_1950', '1950年代', '1950年代', 'the 1950s', '1950s'], ['er_1970', '1970年代', '1970年代', 'the 1970s', '1970s'], ['er_1980', '1980年代', '1980年代', 'the 1980s', '1980s'],
  ['er_1990', '1990年代', '1990年代', 'the 1990s', '1990s'], ['er_y2k', '2000年代（Y2K）', '2000年代の Y2K', 'the Y2K era of the 2000s', 'y2k aesthetic'],
  ['er_medieval', '中世ヨーロッパ', '中世ヨーロッパ', 'medieval Europe', 'medieval europe'], ['er_victoria', 'ヴィクトリア朝', 'ヴィクトリア朝のイギリス', 'Victorian-era England', 'victorian era'],
  ['er_deco', 'アール・デコ', 'アール・デコの時代', 'the Art Deco era', 'art deco'], ['er_near', '近未来', '近未来', 'the near future', 'near future'], ['er_far', '遠い未来', '遠い未来', 'the far future', 'far future']]))
_insert_after('fin', 'mood', ['era'])
_new(dict(k='paper', t='画材・紙の質感（絵のとき）', one=True, sec='mat', own=True, jp='画材の質感は、', ep='Medium texture', opts=[
  ['pa_washi', '和紙', '和紙のやわらかな繊維', 'soft fibers of washi paper', 'washi paper texture'], ['pa_water', '水彩紙', '水彩紙のでこぼこ', 'textured watercolor paper', 'watercolor paper texture'],
  ['pa_canvas', 'キャンバス', 'キャンバスの布目', 'canvas weave', 'canvas texture'], ['pa_kraft', 'クラフト紙', 'クラフト紙の茶色い地', 'brown kraft paper', 'kraft paper'],
  ['pa_old', '古い紙', '黄ばんだ古い紙', 'aged, yellowed paper', 'aged paper'], ['pa_grid', '方眼紙', '方眼紙', 'grid paper', 'grid paper'],
  ['pa_black', '黒い紙', '黒い紙', 'black paper', 'black paper'], ['pa_cloth', '布', '布地', 'fabric', 'fabric texture']]))
_insert_after('fin', 'mat', ['paper'])
_new(dict(k='textcol', t='文字の色', one=True, sec='-', opts=[
  ['tc_white', '白', '白', 'in white', 'white text'], ['tc_black', '黒', '黒', 'in black', 'black text'], ['tc_gold', '金', '金色', 'in gold', 'gold text'],
  ['tc_red', '赤', '赤', 'in red', 'red text'], ['tc_navy', '紺', '紺', 'in navy', 'navy text'], ['tc_outline', '白いふちどり', '白いふちどりをつけた色', 'with a white outline', 'outlined text']]))
_new(dict(k='textpos', t='文字の位置', one=True, sec='-', opts=[
  ['tp_top', '上', '画面の上', 'placed at the top', 'text at top'], ['tp_bottom', '下', '画面の下', 'placed at the bottom', 'text at bottom'],
  ['tp_center', '中央', '画面の中央', 'placed in the center', 'centered text'], ['tp_tl', '左上', '画面の左上', 'placed in the top-left corner', 'text top left'],
  ['tp_br', '右下', '画面の右下', 'placed in the bottom-right corner', 'text bottom right'], ['tp_vert', '右側に縦書き', '画面の右側に縦書きで', 'set vertically on the right side', 'vertical text'],
  ['tp_band', '帯の上', '画面の下の帯の上', 'on a banner strip near the bottom', 'text banner']]))
_insert_after('fin', 'font', ['textcol', 'textpos'])

# ---- 今ある項目に足す ----
_ext('rel', [['rl_senpai', '先輩と後輩', '先輩と後輩の', 'a senior and a junior colleague', 'senior and junior'], ['rl_sib', 'おとなのきょうだい', 'おとなのきょうだいの', 'adult siblings', 'adult siblings'],
  ['rl_parent', 'おとなの親子', 'おとなの親子の', 'an adult parent and their grown child', 'parent and adult child'], ['rl_mate', 'チームメイト', 'チームメイトの', 'teammates', 'teammates']])
_ext('hstyle', [
  ['hs_yuru', 'ゆるふわ', 'ゆるくふんわり巻いた', 'loose, airy curls', 'loose curls'], ['hs_inner', '内巻き', '毛先を内側に巻いた', 'ends curled under', 'curled under ends'],
  ['hs_outer', '外ハネ', '毛先を外にはねさせた', 'ends flipped out', 'flipped out ends'], ['hs_onelen', 'ワンレン', '長さをそろえたワンレングス', 'a one-length cut', 'one length cut'],
  ['hs_hime', '姫カット', '顔まわりをそろえた姫カット', 'a hime cut with straight side locks', 'hime cut'], ['hs_asym', 'アシンメトリー', '左右の長さがちがうアシンメトリー', 'an asymmetrical cut', 'asymmetrical haircut'],
  ['hs_regent', 'リーゼント', 'リーゼント', 'a pompadour', 'pompadour'], ['hs_slayer', 'ショートレイヤー', '段を入れたショートレイヤー', 'a short layered cut', 'short layered hair'],
  ['hs_spiral', 'スパイラルパーマ', 'スパイラルパーマ', 'a spiral perm', 'spiral perm'], ['hs_dread', 'ドレッド', 'ドレッドヘア', 'dreadlocks', 'dreadlocks'],
  ['hs_cornrow', 'コーンロウ', 'コーンロウ', 'cornrows', 'cornrows'], ['hs_afro', 'アフロ', 'アフロヘア', 'an afro', 'afro'], ['hs_sideshave', '片側を刈り上げる', '片側だけ刈り上げた', 'one side shaved', 'side shave']])
_fo('hstyle', ['hs_hime']); _mo('hstyle', ['hs_regent', 'hs_slayer'])
_ext('harr', [['ha_messy', 'ゆるいお団子', 'ゆるくくずしたお団子', 'a loose, messy bun', 'messy bun'], ['ha_sbraid', 'サイドの三つ編み', '片側に流した三つ編み', 'a side braid', 'side braid'],
  ['ha_crown', '編みこみのカチューシャ', '頭の上を編みこんだカチューシャ風', 'a crown braid', 'crown braid'], ['ha_halfbun', 'ハーフお団子', '上半分だけのお団子', 'a half-up bun', 'half bun'],
  ['ha_wa', '和装のまとめ髪', '和装に合うまとめ髪', 'an elegant updo suited to a kimono', 'traditional updo'], ['ha_band', 'ヘアバンドで上げる', 'ヘアバンドで前髪を上げている', 'hair held back with a headband', 'hair held back']])
_fo('harr', ['ha_messy', 'ha_sbraid', 'ha_crown', 'ha_halfbun', 'ha_wa'])
_ext('makeup', [['mk_dewy', 'ツヤ肌', 'ツヤのある肌のメイク', 'dewy-skin makeup', 'dewy skin'], ['mk_mattebase', 'マット肌', 'さらっとしたマット肌のメイク', 'matte-skin makeup', 'matte makeup'],
  ['mk_orange', 'オレンジ系', 'オレンジ系のメイク', 'warm orange-toned makeup', 'orange makeup'], ['mk_pinkt', 'ピンク系', 'ピンク系のメイク', 'soft pink-toned makeup', 'pink makeup'],
  ['mk_bordeaux', 'ボルドーの口紅', 'ボルドーの口紅', 'deep burgundy lipstick', 'burgundy lipstick'], ['mk_wa', '和装に合うメイク', '和装に合う上品なメイク', 'refined makeup suited to a kimono', 'elegant traditional makeup']])
_ext('glasses', [['gl_cat', 'キャットアイ', 'キャットアイのめがね', 'cat-eye glasses', 'cat eye glasses'], ['gl_big', '大きめのフレーム', '大きめのフレームのめがね', 'oversized glasses', 'oversized glasses'],
  ['gl_tint', '色つきレンズ', 'うすい色つきレンズのめがね', 'lightly tinted glasses', 'tinted glasses'], ['gl_gold', '金ぶち', '細い金ぶちのめがね', 'thin gold-rimmed glasses', 'gold rimmed glasses']])
_ext('acc', [['ac_tiepin', 'ネクタイピン', 'ネクタイピン', 'a tie clip', 'tie clip'], ['ac_cuff', 'カフス', 'カフスボタン', 'cufflinks', 'cufflinks'], ['ac_stole', 'ストール', 'ストール', 'a stole', 'stole'],
  ['ac_earcuff', 'イヤーカフ', 'イヤーカフ', 'an ear cuff', 'ear cuff'], ['ac_chain', 'メガネチェーン', 'メガネチェーン', 'an eyeglass chain', 'glasses chain'], ['ac_pearl', 'パールのネックレス', 'パールのネックレス', 'a pearl necklace', 'pearl necklace'],
  ['ac_bangle', 'バングル', 'バングル', 'a bangle', 'bangle'], ['ac_brooch', 'ブローチ', 'ブローチ', 'a brooch', 'brooch'], ['ac_pinbadge', '缶バッジ', '缶バッジ', 'pin badges', 'pin badges']])
_ext('top', [['tp_kvest', 'ニットベスト', 'ニットベスト', 'a knit vest', 'knit vest'], ['tp_shirtjk', 'シャツジャケット', 'シャツジャケット', 'a shirt jacket', 'shirt jacket'],
  ['tp_bow', 'ボウタイブラウス', 'ボウタイブラウス', 'a bow-tie blouse', 'bow blouse'], ['tp_cutsew', '長袖カットソー', '長袖のカットソー', 'a long-sleeve top', 'long sleeve top'],
  ['tp_zip', 'ジップパーカー', 'ジップパーカー', 'a zip-up hoodie', 'zip hoodie'], ['tp_henley', 'ヘンリーネック', 'ヘンリーネックのシャツ', 'a henley shirt', 'henley shirt']])
_fo('top', ['tp_bow'])
_ext('outer', [['ot_nocollar', 'ノーカラージャケット', 'ノーカラージャケット', 'a collarless jacket', 'collarless jacket'], ['ot_duffle', 'ダッフルコート', 'ダッフルコート', 'a duffle coat', 'duffle coat'],
  ['ot_mods', 'モッズコート', 'モッズコート', 'a parka with a fur-trimmed hood', 'mods coat'], ['ot_soutien', 'ステンカラーコート', 'ステンカラーコート', 'a balmacaan coat', 'balmacaan coat'],
  ['ot_quilt', 'キルティングジャケット', 'キルティングジャケット', 'a quilted jacket', 'quilted jacket'], ['ot_gown', 'ガウンコート', 'ガウンコート', 'a robe coat', 'robe coat']])
_ext('bottom', [['bt_taper', 'テーパードパンツ', 'テーパードパンツ', 'tapered trousers', 'tapered pants'], ['bt_gaucho', 'ガウチョパンツ', 'ガウチョパンツ', 'gaucho pants', 'gaucho pants'],
  ['bt_culotte', 'キュロット（ひざ丈）', 'ひざ丈のキュロット', 'knee-length culottes', 'culottes'], ['bt_sweat', 'スウェットパンツ', 'スウェットパンツ', 'sweatpants', 'sweatpants'],
  ['bt_densk', 'デニムスカート（ひざ下）', 'ひざ下のデニムスカート', 'a below-the-knee denim skirt', 'midi denim skirt'], ['bt_mermaid', 'マーメイドスカート（ひざ下）', 'ひざ下のマーメイドスカート', 'a below-the-knee mermaid skirt', 'midi mermaid skirt']])
_fo('bottom', ['bt_culotte', 'bt_densk', 'bt_mermaid'])
_ext('dress', [['dr_jsk', 'ジャンパースカート', 'ジャンパースカート', 'a pinafore dress over a blouse', 'pinafore dress'], ['dr_maxi', 'マキシワンピース', 'くるぶしまでのマキシワンピース', 'an ankle-length maxi dress', 'maxi dress'], ['dr_wrap', 'ラップワンピース（ひざ下）', 'ひざ下のラップワンピース', 'a below-the-knee wrap dress', 'wrap dress']])
_ext('shoes', [['sh_chelsea', 'サイドゴアブーツ', 'サイドゴアブーツ', 'Chelsea boots', 'chelsea boots'], ['sh_hightop', 'ハイカットスニーカー', 'ハイカットスニーカー', 'high-top sneakers', 'high top sneakers'],
  ['sh_long', 'ロングブーツ', 'ロングブーツ', 'tall boots', 'knee high boots'], ['sh_setta', '雪駄', '雪駄', 'setta sandals', 'setta'], ['sh_ballet', 'バレエシューズ', 'バレエシューズ', 'ballet flats', 'ballet flats'],
  ['sh_mule', 'ミュール', 'ミュール', 'mules', 'mules'], ['sh_moc', 'モカシン', 'モカシン', 'moccasins', 'moccasins']])
_fo('shoes', ['sh_long', 'sh_ballet', 'sh_mule']); _mo('shoes', ['sh_setta'])
_ext('wtheme', [['wt_natural', 'ナチュラル（リネン・コットン）', 'リネンやコットンのナチュラルな服', 'natural linen and cotton clothing', 'natural fashion'],
  ['wt_tech', 'テックウェア', '機能的な黒のテックウェア', 'functional black techwear', 'techwear'], ['wt_boho', 'ボヘミアン', 'ボヘミアンな服', 'bohemian clothing', 'boho fashion'],
  ['wt_artist', 'アーティスト風', '絵の具のついたアーティスト風の服', 'an artist’s paint-flecked work clothes', 'artist outfit'], ['wt_sportmix', 'スポーツミックス', 'スポーツウェアをまぜたコーディネート', 'a sporty mixed outfit', 'athleisure'],
  ['wt_victoria', 'ヴィクトリア朝の服', 'ヴィクトリア朝の服', 'Victorian-era clothing', 'victorian clothing'], ['wt_taisho', '大正ロマン', '大正ロマンの装い（袴とブーツなど）', 'Taisho-era romantic attire, such as hakama with boots', 'taisho roman fashion'],
  ['wt_showa', '昭和レトロの服', '昭和レトロの服', 'nostalgic Showa-era clothing', 'showa retro fashion']])
_order('wtheme', [('仕事', ['wt_suit', 'wt_bc', 'wt_office', 'wt_work']),
  ('ふだん', ['wt_casual', 'wt_smart', 'wt_fem', 'wt_natural', 'wt_trad', 'wt_amekaji', 'wt_used', 'wt_street', 'wt_sportmix', 'wt_tech', 'wt_minimal', 'wt_mode', 'wt_boho', 'wt_vintage', 'wt_punk', 'wt_gothic', 'wt_artist', 'wt_room', 'wt_pajama']),
  ('おでかけ・式', ['wt_outdoor', 'wt_sport', 'wt_resort', 'wt_formal', 'wt_guest', 'wt_wdress', 'wt_tux', 'wt_stage']),
  ('和装・時代', ['wt_kimono', 'wt_yukata', 'wt_hakama', 'wt_jinbei', 'wt_wamod', 'wt_taisho', 'wt_showa', 'wt_edo', 'wt_victoria']),
  ('行事・空想', ['wt_halloween', 'wt_santa', 'wt_fantasy', 'wt_sf', 'wt_steam', 'wt_ninja', 'wt_samurai', 'wt_hero'])])
_ext('job', [['jb_dentist', '歯科医', '歯科医の白衣', 'a dentist in a white coat', 'dentist'], ['jb_recept', '受付', '受付の制服', 'a receptionist uniform', 'receptionist'],
  ['jb_hotel', 'ホテルのスタッフ', 'ホテルのスタッフの制服', 'a hotel staff uniform', 'hotel staff'], ['jb_clean', '清掃スタッフ', '清掃スタッフの作業着', 'a cleaning staff uniform', 'cleaning staff'],
  ['jb_sushi', '寿司職人', '寿司職人の白い調理服', 'a sushi chef’s white uniform', 'sushi chef'], ['jb_ramen', 'ラーメン店主', 'ラーメン店主のタオルとTシャツ', 'a ramen shop owner with a head towel', 'ramen chef'],
  ['jb_bar', 'バーテンダー', 'バーテンダーのベストと蝶ネクタイ', 'a bartender’s vest and bow tie', 'bartender'], ['jb_somm', 'ソムリエ', 'ソムリエのエプロン', 'a sommelier’s apron', 'sommelier'],
  ['jb_captain', '船長', '船長の制服と帽子', 'a ship captain’s uniform and cap', 'ship captain'], ['jb_painter', '画家', '絵の具のついた画家のエプロン', 'a painter’s smock', 'painter'],
  ['jb_potter', '陶芸家', '陶芸家の作業着', 'a potter’s work clothes', 'potter'], ['jb_tailor', '仕立て屋', '仕立て屋のベストとメジャー', 'a tailor’s vest with a measuring tape', 'tailor'],
  ['jb_reporter', '記者', '記者のジャケットと手帳', 'a reporter’s jacket with a notepad', 'reporter'], ['jb_announcer', 'アナウンサー', 'アナウンサーのきちんとした服', 'a news anchor’s polished outfit', 'news anchor']])
_ext('pose', [['p_deskl', '机にもたれる', '机にもたれている', 'leaning against a desk', 'leaning on desk'], ['p_armsup', '両手を上げる', '両手を上げて喜んでいる', 'raising both arms in joy', 'arms raised'],
  ['p_window', '窓の外を見る', '窓の外を見ている', 'looking out of a window', 'looking out window'], ['p_coffeewalk', 'コーヒーを持って歩く', 'コーヒーを持って歩いている', 'walking with a coffee cup', 'walking with coffee'],
  ['p_stairs', '階段に座る', '階段に座っている', 'sitting on stairs', 'sitting on stairs'], ['p_present2', '資料を見せる', '資料を相手に見せている', 'showing a document to someone', 'showing document']])
_order('pose', [('立つ', ['p_stand', 'p_contra', 'p_arms', 'p_hip', 'p_pocket', 'p_lean', 'p_deskl']),
  ('座る・休む', ['p_sit', 'p_cross', 'p_floor', 'p_stairs', 'p_squat', 'p_kneel', 'p_relax', 'p_nap']),
  ('動く', ['p_walk', 'p_coffeewalk', 'p_run', 'p_jump', 'p_armsup', 'p_stretch', 'p_dance', 'p_bike', 'p_hike', 'p_umb', 'p_lookup', 'p_window']),
  ('身ぶり・2人で', ['p_wave', 'p_point', 'p_bow', 'p_shake', 'p_high5', 'p_hug', 'p_toast', 'p_clap', 'p_cheer', 'p_think', 'p_talk']),
  ('仕事', ['p_pc', 'p_write', 'p_explain', 'p_present2', 'p_phone', 'p_carry', 'p_check', 'p_scan', 'p_drive']),
  ('暮らし・趣味', ['p_read', 'p_cup', 'p_eat', 'p_cook', 'p_selfie', 'p_photo', 'p_guitar', 'p_sing', 'p_paint', 'p_water', 'p_shopbag', 'p_pet', 'p_yoga', 'p_breath'])])
_ext('scene', [['sc_commute', '通勤', '朝、通勤している場面', 'a morning commute scene', 'commuting'], ['sc_lunch', 'ランチ', '同僚とランチをしている場面', 'a lunch-with-coworkers scene', 'lunch'],
  ['sc_afterwork', '仕事帰りの一杯', '仕事帰りに一杯楽しんでいる場面', 'an after-work drink scene', 'after work drinks'], ['sc_study', '資格の勉強', '資格の勉強をしている場面', 'a scene of studying for a certification', 'studying'],
  ['sc_outing', 'ふたりでおでかけ', 'ふたりで出かけている場面', 'a scene of two people out together', 'outing'], ['sc_museum', '美術館めぐり', '美術館で作品を見ている場面', 'a scene of viewing art in a museum', 'museum visit'],
  ['sc_onsen', '温泉旅行', '温泉旅行を楽しんでいる場面', 'a hot-spring trip scene', 'onsen trip'], ['sc_sight', '観光', '観光地を歩いている場面', 'a sightseeing scene', 'sightseeing'],
  ['sc_volunteer', 'ボランティア', 'ボランティアをしている場面', 'a volunteering scene', 'volunteering'], ['sc_craft', 'ものづくり', '手作業でものを作っている場面', 'a handcrafting scene', 'crafting'],
  ['sc_pottery', '陶芸', '陶芸をしている場面', 'a pottery scene', 'pottery'], ['sc_ikebana', '生け花', '花を生けている場面', 'an ikebana flower-arranging scene', 'ikebana'],
  ['sc_tea', '茶道', 'お茶をたてている場面', 'a tea ceremony scene', 'tea ceremony'], ['sc_shodo', '書道', '筆で字を書いている場面', 'a calligraphy scene', 'calligraphy'],
  ['sc_karaoke', 'カラオケ', 'カラオケで歌っている場面', 'a karaoke scene', 'karaoke'], ['sc_board', 'ボードゲーム', 'ボードゲームで遊んでいる場面', 'a board game scene', 'board games']])
_order('scene', [('仕事・学び', ['sc_meet', 'sc_present', 'sc_train', 'sc_interview', 'sc_remote', 'sc_serve', 'sc_site', 'sc_success', 'sc_commute', 'sc_lunch', 'sc_afterwork', 'sc_study']),
  ('暮らし', ['sc_cafe', 'sc_read', 'sc_game', 'sc_board', 'sc_movie', 'sc_shop', 'sc_walk', 'sc_morning', 'sc_night', 'sc_cookhome', 'sc_cleanup']),
  ('おでかけ・行事', ['sc_travel', 'sc_sight', 'sc_onsen', 'sc_outing', 'sc_museum', 'sc_picnic', 'sc_hanami', 'sc_fes', 'sc_fire', 'sc_camp', 'sc_bbq', 'sc_party', 'sc_karaoke', 'sc_bday', 'sc_wedding', 'sc_hatsu', 'sc_xmas']),
  ('スポーツ', ['sc_run', 'sc_yoga', 'sc_gym', 'sc_hike', 'sc_ski', 'sc_surf', 'sc_cycle', 'sc_golf', 'sc_tennis', 'sc_soccer', 'sc_fish']),
  ('趣味・習いごと', ['sc_garden', 'sc_paint', 'sc_music', 'sc_sing', 'sc_photo', 'sc_craft', 'sc_pottery', 'sc_ikebana', 'sc_tea', 'sc_shodo', 'sc_volunteer'])])
_ext('light', [['l_split', '顔の半分に影（スプリット）', '顔の半分だけを照らすスプリットライト', 'split lighting that lights half the face', 'split lighting'],
  ['l_butterfly', '上からの美しい光（バタフライ）', '正面の上から当てるバタフライライト', 'butterfly lighting from above the camera', 'butterfly lighting'],
  ['l_rim2', '両側から輪郭を照らす', '両側から輪郭を照らすリムライト', 'twin rim lights outlining the subject', 'double rim light'],
  ['l_gel', '色つきの光（ピンクと青）', 'ピンクと青の色つきの光', 'colored gel lighting in pink and blue', 'pink and blue gel lighting']])
_ext('tone', [['o_bleach', '銀残し（色うすく渋く）', '銀残しのような、色をおさえた渋い色', 'a bleach-bypass look with muted, contrasty color', 'bleach bypass'],
  ['o_cross', 'クロスプロセス', '色が転んだクロスプロセス', 'a cross-processed color shift', 'cross processing'], ['o_duo', '2色（デュオトーン）', '2色だけのデュオトーン', 'a two-color duotone', 'duotone'],
  ['o_sunsetc', '夕焼け色', '夕焼けのようなオレンジと紫', 'sunset oranges and purples', 'sunset palette'], ['o_moody', 'ムーディな暗め', '暗めでしっとりした色', 'dark, moody colors', 'moody dark tones']])
_ext('cam', [['cm_90s', '90年代のフィルム写真', '90年代のフィルム写真のような写り', 'the look of a 1990s film snapshot', '90s film photo'],
  ['cm_y2k', '2000年代のデジカメ', '2000年代の小さなデジカメで撮ったような写り', 'the look of an early-2000s compact digital camera', 'y2k digital camera, flash'],
  ['cm_showa', '昭和の写真', '昭和の古い写真のような写り', 'the look of an old Showa-era photograph', 'old showa photo']])
_ext('pos', [['ps_golden', '黄金比', '黄金比を意識した構図', 'a golden-ratio composition', 'golden ratio composition'], ['ps_bottom', '下に余白', '下に文字を入れる余白を空ける', 'empty space at the bottom for text', 'copy space at bottom'],
  ['ps_small', '真ん中に小さく', '主題を真ん中に小さく置き、まわりを広く', 'the subject small in the center with lots of space around it', 'small subject, vast space']])

# ---------- おすすめセット（女性・男性を増やす。分類は仕事・暮らし・季節・創作のどれか。女性・男性のタブには人物の種類で自動で入る） ----------
IMG_PRESETS += [
  # 女性
  dict(id='pf_profile', c='work', name='女性のビジネスプロフィール', s=dict(kind='kf', purpose='pu_profile', ar='a45', style='s_photo', shoot='sp_id', num='n1', age='g30', region='rg_jp', posture='po_str', hlen='hl_m', hstyle=['hs_inner'], hcol='hc_dbr', makeup=['mk_biz'], wtheme='wt_suit', top=['tp_blouse'], acc=['ac_neck'], expr='e_soft', gaze='gz_cam', facing='fc_34', pose='p_stand', bg='b_grad', light='l_butterfly', shot='c_bust', lens='z_85', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_skin', 're_asym', 're_glam'], avoid=['v_text'])),
  dict(id='pf_present', c='work', name='発表する女性', s=dict(kind='kf', purpose='pu_slide', ar='a169', style='s_photo', num='n1', age='g40', region='rg_jp', hlen='hl_bob', hcol='hc_bk', glasses='gl_thin', wtheme='wt_bc', scene='sc_present', expr='e_conf', gaze='gz_far', pose='p_explain', hand=['hd_open'], bg='b_stage', light='l_spot', shot='c_waist', angle='v_low', lens='z_85', dof='d_bokeh', pos='ps_l', tone='o_cool', mood=['m_pro'], real=['re_hand', 're_skin'], avoid=['v_text'])),
  dict(id='pf_nurse', c='work', name='看護師', s=dict(kind='kf', purpose='pu_recruit', ar='a32', style='s_photo', shoot='sp_snap', num='n1', age='g30', region='rg_jp', hlen='hl_m', harr='ha_low', hcol='hc_dbr', job='jb_nurse', acc=['ac_badge'], expr='e_smile', pose='p_stand', item=['i_board'], bg='b_hosp', light='l_soft', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_clean', 'm_warm'], real=['re_skin', 're_hand'], avoid=['v_text'])),
  dict(id='pf_lab', c='work', name='白衣の研究者', s=dict(kind='kf', purpose='pu_recruit', ar='a169', style='s_photo', num='n1', age='g30', region='rg_ea', hlen='hl_l', harr='ha_pony', hcol='hc_bk', glasses='gl_thin', job='jb_lab', scene='sc_site', expr='e_focus', gaze='gz_hand', pose='p_check', bg='b_lab', light='l_soft', shot='c_waist', lens='z_50', dof='d_bokeh', pos='ps_r', tone='o_cool', mood=['m_clean'], real=['re_hand', 're_light'])),
  dict(id='pf_florist', c='work', name='花屋で働く女性', s=dict(kind='kf', purpose='pu_news', ar='a45', style='s_photo', shoot='sp_snap', num='n1', age='g20b', region='rg_jp', hlen='hl_semi', harr='ha_half', hcol='hc_br', job='jb_florist', expr='e_smile', pose='p_water', bg='b_shop', time='t_morn', light='l_win', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_warm', mood=['m_fresh'], real=['re_life', 're_hand'])),
  dict(id='pf_autumn', c='life', name='秋のコーディネート（ファッション写真）', s=dict(kind='kf', purpose='pu_post', ar='a34', style='s_photo', shoot='sp_fashion', num='n1', age='g20b', region='rg_jp', build='bd_slender', hlen='hl_l', hstyle=['hs_yuru'], hcol='hc_br', wtheme='wt_smart', top=['tp_knit'], outer='ot_trench', bottom='bt_pleat', shoes='sh_boots', wcol=['wc_bg', 'wc_br'], wmat=['wm_wool'], expr='e_soft', facing='fc_34', pose='p_walk', bg='b_momiji', season='se_aut', light='l_back', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_film', mood=['m_calm'], real=['re_wear', 're_cam'])),
  dict(id='pf_rain', c='life', name='雨の日の街角', s=dict(kind='kf', purpose='pu_room', ar='a23', style='s_film', num='n1', age='g30', hlen='hl_bob', hcol='hc_bk', outer='ot_soutien', wcol=['wc_kh'], expr='e_calm', gaze='gz_far', pose='p_umb', bg='b_city', weather='we_rain', time='t_blue', light='l_neon', shot='c_full', lens='z_50', dof='d_bokeh', tone='o_teal', mood=['m_quiet', 'm_lonely'], real=['re_cam', 're_light'])),
  dict(id='pf_cafe', c='life', name='カフェで読書する女性', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_snap', num='n1', age='g30', region='rg_jp', hlen='hl_m', hcol='hc_dbr', glasses='gl_round', wtheme='wt_natural', scene='sc_cafe', expr='e_calm', gaze='gz_hand', pose='p_read', item=['i_book', 'i_cup'], bg='b_cafe', time='t_after', light='l_win', shot='c_waist', lens='z_50', dof='d_f14', tone='o_warm', mood=['m_cozy'], real=['re_skin', 're_life', 're_cam'])),
  dict(id='pf_winter', c='life', name='冬のコートとマフラー', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', region='rg_jp', hlen='hl_l', hcol='hc_dbr', outer='ot_duffle', acc=['ac_scarf'], wcol=['wc_cr', 'wc_rd'], expr='e_smile', gaze='gz_cam', pose='p_walk', bg='b_city', season='se_win', weather='we_snow', time='t_blue', light='l_illumi', shot='c_waist', lens='z_85', dof='d_f14', tone='o_warm', mood=['m_cozy'], real=['re_skin', 're_cam'])),
  dict(id='pf_yoga', c='life', name='朝のヨガ', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g30', region='rg_jp', build='bd_toned', hlen='hl_l', harr='ha_bun', wtheme='wt_sport', scene='sc_yoga', expr='e_calm', gaze='gz_close', pose='p_yoga', item=['i_mat'], bg='b_balcony', time='t_dawn', light='l_soft', shot='c_full', lens='z_35', dof='d_bokeh', tone='o_nat', mood=['m_fresh', 'm_quiet'], real=['re_skin', 're_cam'])),
  dict(id='pf_photo', c='life', name='カメラ好きの女性', s=dict(kind='kf', purpose='pu_icon', ar='a11', style='s_film', num='n1', age='g20b', hlen='hl_s', hcol='hc_ash', acc=['ac_cam', 'ac_beret'], wtheme='wt_used', scene='sc_photo', expr='e_smile', pose='p_photo', bg='b_euro', time='t_gold', light='l_sunset', shot='c_bust', lens='z_50', dof='d_bokeh', tone='o_film', mood=['m_retro'], real=['re_cam'])),
  dict(id='pf_guest', c='season', name='結婚式のゲスト', s=dict(kind='kf', purpose='pu_memory', ar='a23', style='s_photo', shoot='sp_event', num='n1', age='g30', region='rg_jp', hlen='hl_l', harr='ha_updo', hacc=['hk_clip'], makeup=['mk_nat', 'mk_pinkt'], wtheme='wt_guest', dress='dr_party', acc=['ac_pearl'], expr='e_laugh', pose='p_toast', bg='b_chapel', event='ev_wedding', light='l_soft', shot='c_knee', lens='z_85', dof='d_f14', tone='o_pastel', mood=['m_festive'], real=['re_skin', 're_glam'])),
  dict(id='pf_bride', c='season', name='ウェディングドレス', s=dict(kind='kf', purpose='pu_bridal', ar='a23', style='s_photo', shoot='sp_edit', num='n1', age='g30', region='rg_jp', hlen='hl_l', harr='ha_updo', acc=['ac_veil'], wtheme='wt_wdress', item=['i_flower'], expr='e_soft', gaze='gz_down', facing='fc_34', pose='p_stand', bg='b_chapel', event='ev_wedding', light='l_win', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_high', mood=['m_romance'], real=['re_skin', 're_glam'])),
  dict(id='pf_witch', c='season', name='ハロウィンの魔女の仮装', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_cine', num='n1', age='g20b', hlen='hl_l', hcol='hc_bk', wtheme='wt_halloween', expr='e_mischief', pose='p_stand', item=['i_lantern'], bg='b_city', event='ev_halloween', time='t_night', light='l_candle', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_fun'])),
  dict(id='pf_taisho', c='create', name='大正ロマンの女性（イラスト）', s=dict(kind='kf', purpose='pu_illust', ar='a23', style='s_nouveau', num='n1', age='g20a', hlen='hl_l', harr='ha_half', hacc=['hk_ribbon'], wtheme='wt_taisho', era='er_taisho', expr='e_soft', pose='p_walk', item=['i_umb'], bg='b_city', season='se_spr', tone='o_jp', mood=['m_retro', 'm_romance'], paper='pa_washi')),
  dict(id='pf_mage', c='create', name='魔法使いの女性キャラクター', s=dict(kind='kf', purpose='pu_chara', ar='a34', style='s_anime', num='n1', age='g20a', prop='pr7', eye='ey_big', eyecol='ec_gr', hlen='hl_vl', hstyle=['hs_wave'], hcol='hc_sv', wtheme='wt_fantasy', outer='ot_cape', expr='e_conf', pose='p_point', bg='b_maglib', light='l_back', tone='o_cool', mood=['m_myst'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pf_chibi', c='create', name='ちびキャラのアイコン（女性）', s=dict(kind='kf', purpose='pu_icon', ar='a11', style='s_chibi', num='n1', prop='pr2', eye='ey_big', hlen='hl_m', harr='ha_pony', hcol='hc_br', wtheme='wt_casual', expr='e_laugh', pose='p_wave', bg='b_plain', tone='o_pastel', mood=['m_cute'], qual=['q_line'], avoid=['v_text'])),
  # 男性
  dict(id='pm_chef', c='work', name='厨房の料理人', s=dict(kind='km', purpose='pu_recruit', ar='a169', style='s_photo', shoot='sp_snap', num='n1', age='g40', region='rg_jp', job='jb_chef', expr='e_focus', gaze='gz_hand', pose='p_cook', bg='b_proktchn', light='l_warm', shot='c_waist', lens='z_35', dof='d_bokeh', motion='mo_blur', tone='o_warm', mood=['m_pro'], real=['re_hand', 're_wear', 're_light'])),
  dict(id='pm_build', c='work', name='建設現場の監督', s=dict(kind='km', purpose='pu_recruit', ar='a169', style='s_photo', num='n1', age='g50', region='rg_jp', build='bd_stocky', job='jb_build', expr='e_conf', gaze='gz_far', pose='p_point', item=['i_board'], bg='b_constr', time='t_morn', light='l_hard', shot='c_waist', angle='v_low', lens='z_35', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_wear', 're_skin'])),
  dict(id='pm_eng', c='work', name='IT エンジニア', s=dict(kind='km', purpose='pu_recruit', ar='a169', style='s_photo', num='n1', age='g20b', region='rg_jp', hlen='hl_s', hstyle=['hs_mash'], hcol='hc_bk', glasses='gl_black', job='jb_eng', expr='e_focus', pose='p_pc', bg='b_cowork', light='l_screen', shot='c_waist', lens='z_35', dof='d_bokeh', pos='ps_r', tone='o_cool', mood=['m_future'], real=['re_light', 're_life'])),
  dict(id='pm_barista', c='work', name='バリスタ', s=dict(kind='km', purpose='pu_product', ar='a45', style='s_photo', shoot='sp_snap', num='n1', age='g30', hlen='hl_s', beard='be_short', job='jb_barista', expr='e_focus', gaze='gz_hand', pose='p_cup', bg='b_cafe', light='l_win', shot='c_waist', lens='z_50', dof='d_f14', tone='o_film', mood=['m_cozy'], real=['re_hand', 're_wear'])),
  dict(id='pm_newhire', c='work', name='入社式のスーツ姿', s=dict(kind='km', purpose='pu_news', ar='a32', style='s_photo', shoot='sp_event', num='n1', age='g20a', region='rg_jp', posture='po_str', hlen='hl_s', hstyle=['hs_73'], hcol='hc_bk', wtheme='wt_suit', acc=['ac_tie'], event='ev_ceremony', expr='e_nervous', pose='p_bow', bg='b_lobby', season='se_spr', light='l_soft', shot='c_full', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_fresh'], real=['re_skin'])),
  dict(id='pm_street', c='life', name='ストリートファッション', s=dict(kind='km', purpose='pu_post', ar='a34', style='s_photo', shoot='sp_street', num='n1', age='g20b', hlen='hl_s', hstyle=['hs_two'], hcol='hc_ash', wtheme='wt_street', top=['tp_hood'], outer='ot_coach', bottom='bt_cargo', shoes='sh_hightop', acc=['ac_cap'], expr='e_cool', pose='p_pocket', bg='b_city', time='t_after', light='l_hard', shot='c_full', angle='v_low', lens='z_24', tone='o_cool', mood=['m_cool'], real=['re_cam'])),
  dict(id='pm_fish', c='life', name='休日の釣り', s=dict(kind='km', purpose='pu_memory', ar='a32', style='s_photo', num='n1', age='g50', wtheme='wt_outdoor', acc=['ac_cap'], scene='sc_fish', expr='e_calm', pose='p_stand', item=['i_rod'], bg='b_lake', time='t_dawn', weather='we_fog', light='l_soft', shot='c_full', lens='z_35', tone='o_cool', mood=['m_quiet'], real=['re_cam'])),
  dict(id='pm_solocamp', c='life', name='ソロキャンプ', s=dict(kind='km', purpose='pu_thumb', ar='a169', style='s_cine', num='n1', age='g30', beard='be_stub', wtheme='wt_outdoor', outer='ot_mount', scene='sc_camp', expr='e_calm', pose='p_floor', item=['i_cup'], bg='b_camp', time='t_night', light='l_bonfire', shot='c_full', lens='z_35', dof='d_bokeh', tone='o_warm', mood=['m_cozy', 'm_quiet'], real=['re_light', 're_cam'])),
  dict(id='pm_guitar', c='life', name='部屋でギターを弾く', s=dict(kind='km', purpose='pu_music', ar='a11', style='s_film', num='n1', age='g20b', hlen='hl_m', hstyle=['hs_perm'], wtheme='wt_amekaji', scene='sc_music', expr='e_calm', gaze='gz_hand', pose='p_guitar', bg='b_bedroom', time='t_night', light='l_warm', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_film', mood=['m_quiet'], real=['re_hand', 're_life'])),
  dict(id='pm_coat', c='life', name='冬のチェスターコート', s=dict(kind='km', purpose='pu_post', ar='a34', style='s_photo', shoot='sp_fashion', num='n1', age='g30', region='rg_jp', build='bd_slender', hlen='hl_s', hstyle=['hs_center'], outer='ot_chester', top=['tp_turtle'], bottom='bt_slacks', shoes='sh_leather', wcol=['wc_gy', 'wc_bk'], expr='e_cool', facing='fc_34', pose='p_walk', bg='b_euro', season='se_win', light='l_soft', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_muted', mood=['m_cool'], real=['re_wear', 're_cam'])),
  dict(id='pm_jinbei', c='season', name='夏祭りと甚平', s=dict(kind='km', purpose='pu_memory', ar='a45', style='s_photo', num='n1', age='g30', region='rg_jp', wtheme='wt_jinbei', shoes='sh_setta', item=['i_uchiwa'], scene='sc_fes', expr='e_laugh', pose='p_walk', bg='b_matsuri', event='ev_natsu', time='t_night', light='l_warm', shot='c_waist', lens='z_35', dof='d_f14', tone='o_warm', mood=['m_festive'], real=['re_cam'])),
  dict(id='pm_groom', c='season', name='タキシードの新郎', s=dict(kind='km', purpose='pu_bridal', ar='a23', style='s_photo', shoot='sp_edit', num='n1', age='g30', region='rg_jp', hlen='hl_s', hstyle=['hs_back'], wtheme='wt_tux', acc=['ac_bow'], expr='e_soft', facing='fc_34', pose='p_stand', bg='b_chapel', event='ev_wedding', light='l_win', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_high', mood=['m_romance'], real=['re_skin', 're_glam'])),
  dict(id='pm_santa', c='season', name='サンタの衣装（クリスマス）', s=dict(kind='km', purpose='pu_xmas', ar='a45', style='s_photo', num='n1', age='g60', beard='be_gray', wtheme='wt_santa', expr='e_laugh', pose='p_wave', item=['i_gift'], bg='b_home', event='ev_xmas', light='l_illumi', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_festive', 'm_cozy'])),
  dict(id='pm_hakama', c='season', name='式典の羽織袴', s=dict(kind='km', purpose='pu_memory', ar='a23', style='s_photo', shoot='sp_event', num='n1', age='g20a', region='rg_jp', hlen='hl_s', wtheme='wt_hakama', outer='ot_haori', shoes='sh_setta', event='ev_ceremony', expr='e_proud', pose='p_stand', bg='b_shrine', season='se_win', light='l_soft', shot='c_full', lens='z_50', dof='d_bokeh', tone='o_jp', mood=['m_festive'])),
  dict(id='pm_samurai', c='create', name='侍（物語の表紙）', s=dict(kind='km', purpose='pu_cover', ar='a23', style='s_ink', num='n1', age='g30', hlen='hl_l', harr='ha_mbun', wtheme='wt_samurai', era='er_edo', expr='e_serious', gaze='gz_far', facing='fc_turn', pose='p_stand', bg='b_forest', weather='we_fog', pos='ps_c', tone='o_mono', mood=['m_tense', 'm_epic'], paper='pa_washi', avoid=['v_text'])),
  dict(id='pm_knight', c='create', name='騎士のキャラクター設定画', s=dict(kind='km', purpose='pu_chara', ar='a169', style='s_anime', num='n1', age='g20b', prop='pr8', build='bd_toned', hlen='hl_m', hcol='hc_blonde', eyecol='ec_bl', wtheme='wt_fantasy', outer='ot_cape', shoes='sh_boots', expr='e_conf', pose='p_stand', bg='b_plain', light='l_soft', sheet='sh_turn', qual=['q_line'], avoid=['v_text'])),
  dict(id='pm_writer', c='create', name='書斎の作家（昭和レトロ）', s=dict(kind='km', purpose='pu_illust', ar='a43', style='s_film', num='n1', age='g50', hlen='hl_s', glasses='gl_round', job='jb_writer', era='er_showa', scene='sc_read', expr='e_think', pose='p_write', bg='b_homeoffice', time='t_night', light='l_warm', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_sepia', mood=['m_quiet', 'm_retro'])),
]
VID_PRESETS += [
  dict(id='vf_morning', c='life', name='女性の朝のコーヒー（縦）', s=dict(kind='kf', vpurpose='vu_sns', vstyle='vs_slow', age='g30', region='rg_jp', hlen='hl_m', wtheme='wt_room', mvp=['mp_drink', 'mp_lookup'], bg='b_window', time='t_morn', vshot='vh_med', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_win', tone='o_film', mood=['m_quiet'], vaudio=['vo_amb'], vamb=['va_bird'], vratio='vr_916', vlen='vd_8', vreal=['vr_same', 'vr_cam'])),
  dict(id='vf_present', c='work', name='女性の講師が話しはじめる', s=dict(kind='kf', vpurpose='vu_open', vstyle='vs_real', age='g40', region='rg_jp', wtheme='wt_bc', mvp=['mp_bow', 'mp_explain'], bg='b_class', vshot='vh_med', vmove='vm_static', vlens='vl_bokeh', light='l_win', mood=['m_pro'], vaudio=['vo_line'], vvoice='vv_calm', vratio='vr_169', vlen='vd_8', vreal=['vr_same', 'vr_lip', 'vr_hand']), f=dict(vline='みなさん、おはようございます。今日は AI の使い方を学びます。')),
  dict(id='vf_kimono', c='season', name='着物の女性が振り向く（新年）', s=dict(kind='kf', vpurpose='vu_greet', vstyle='vs_cine', age='g20b', region='rg_jp', hlen='hl_l', wtheme='wt_kimono', mvp=['mp_turn', 'mp_laugh'], bg='b_shrine', event='ev_newyear', vshot='vh_med', vmove='vm_arc', vcamspd='vc_slow', vlens='vl_bokeh', light='l_soft', tone='o_jp', mood=['m_festive'], vpace='vp_slowmo', vaudio=['vo_music'], vmusic='vu_bayashi', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
  dict(id='vf_dance', c='create', name='女性のダンス（縦動画）', s=dict(kind='kf', vpurpose='vu_mv', vstyle='vs_dance', age='g20b', wtheme='wt_street', mvp=['mp_dance', 'mp_spin'], bg='b_roof', time='t_gold', vshot='vh_full', vmove='vm_arc', light='l_sunset', tone='o_vivid', mood=['m_energy'], vaudio=['vo_music'], vmusic='vu_pop', vratio='vr_916', vlen='vd_10', vreal=['vr_phys', 'vr_same', 'vr_blur'])),
  dict(id='vm_commute', c='work', name='男性の朝の通勤', s=dict(kind='km', vpurpose='vu_intro', vstyle='vs_cine', age='g30', region='rg_jp', wtheme='wt_suit', mvp=['mp_walk', 'mp_lookup'], bg='b_station', time='t_morn', vshot='vh_full', vmove='vm_follow', light='l_back', tone='o_cool', mood=['m_fresh'], vaudio=['vo_amb', 'vo_music'], vamb=['va_step', 'va_train'], vmusic='vu_piano', vratio='vr_169', vlen='vd_8', vreal=['vr_same', 'vr_phys'])),
  dict(id='vm_chef', c='work', name='料理人の手元（ラーメン）', s=dict(kind='km', vpurpose='vu_ad', vstyle='vs_cm', job='jb_ramen', mvp=['mp_cook'], bg='b_proktchn', vshot='vh_ecu', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_warm', tone='o_warm', vpace='vp_slowmo', vaudio=['vo_amb'], vamb=['va_kitchen'], vratio='vr_916', vlen='vd_6', vreal=['vr_hand', 'vr_phys'])),
  dict(id='vm_run', c='life', name='男性の夜明けのランニング', s=dict(kind='km', vpurpose='vu_ad', vstyle='vs_cine', age='g30', build='bd_ath', wtheme='wt_sport', mvp=['mp_run'], bg='b_sea', time='t_dawn', vshot='vh_full', vangle='va_low', vmove='vm_truck', vcamspd='vc_fast', light='l_back', tone='o_warm', mood=['m_energy', 'm_epic'], vpace='vp_slowmo', vaudio=['vo_amb', 'vo_music'], vamb=['va_wave', 'va_step'], vmusic='vu_trailer', vratio='vr_169', vlen='vd_8', vreal=['vr_phys', 'vr_blur'])),
  dict(id='vm_samurai', c='create', name='霧の森で振り向く侍（物語）', s=dict(kind='km', vpurpose='vu_story', vstyle='vs_cine', age='g30', wtheme='wt_samurai', mvp=['mp_turn', 'mp_look'], bg='b_forest', weather='we_fog', vshot='vh_wide', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_ana', light='l_back', tone='o_bleach', mood=['m_tense', 'm_epic'], vaudio=['vo_amb', 'vo_music'], vamb=['va_wind'], vmusic='vu_trailer', vratio='vr_169', vlen='vd_10', vreal=['vr_phys', 'vr_same'], vavoid=['vx_text'])),
]

# =====================================================================
# 第4版：服の系統・衣装・水着・スポーツ・民族衣装、場面と小物を広げる
# 水着や体の線が出やすい衣装は IMG_CARE に入れ、選ぶと「成人として、上品に、性的に強調しない」文が自動で入る。
# おまかせ（ランダム）では選ばない。デフォルメ（ちびキャラ）・2〜3頭身とは組み合わせない。
# =====================================================================
_ext('wtheme', [
  # ファッションの系統
  ['wt_jirai', '地雷系', '地雷系のファッション（黒とピンク、フリルとリボン、ひざ丈のスカート）', 'Japanese jirai-kei fashion: black and pink, frills and ribbons, a knee-length skirt', 'jirai kei fashion, black and pink, frills, ribbons'],
  ['wt_jiraim', '地雷系（メンズ）', '黒を基調にした地雷系のメンズファッション（ゆったりした黒い服とシルバーの小物）', 'black-based jirai-kei menswear with loose black layers and silver accessories', 'jirai kei menswear, all black, silver accessories'],
  ['wt_ryosan', '量産型', '量産型のファッション（淡いピンクやラベンダー、フリルとリボン、ひざ丈）', 'ryosangata fashion in soft pink and lavender with frills and ribbons, knee-length', 'ryosangata fashion, pastel pink, frills'],
  ['wt_gal', 'ギャル系', '明るく華やかなギャル系のファッション', 'bright, bold Japanese gyaru fashion', 'gyaru fashion, bright colors'],
  ['wt_harajuku', '原宿系（カラフル）', '色を重ねたカラフルな原宿系のファッションと小物', 'colorful Harajuku street fashion with layered colors and playful accessories', 'harajuku fashion, colorful layers'],
  ['wt_korean', '韓国風', '韓国風のきれいめカジュアル', 'Korean-style smart casual fashion', 'korean fashion, smart casual'],
  ['wt_y2k', 'Y2K', '2000年ごろの Y2K 風のファッション', 'Y2K fashion inspired by the early 2000s', 'y2k fashion'],
  ['wt_cityboy', 'シティボーイ', '大きめのシャツとワイドパンツのシティボーイ風', 'relaxed city-boy style with an oversized shirt and wide trousers', 'city boy style, oversized shirt, wide pants'],
  ['wt_visual', 'ヴィジュアル系', 'ヴィジュアル系のバンドのような、黒とレースとシルバーの服', 'a visual-kei inspired outfit in black with lace and silver accents', 'visual kei fashion, black, lace'],
  ['wt_hiphop', 'ヒップホップ', '大きめのパーカーとキャップのヒップホップのファッション', 'hip-hop fashion with an oversized hoodie and a cap', 'hip hop fashion, oversized hoodie'],
  ['wt_skate', 'スケーター', 'ゆったりしたスケーターのファッション', 'loose skater-style clothing', 'skater style'],
  ['wt_ivy', 'アイビー', 'ブレザーとチノパンのアイビーのファッション', 'Ivy League style with a blazer and chinos', 'ivy style, blazer, chinos'],
  ['wt_mori', '森系（ゆったり重ね着）', 'やわらかな色のゆったりした重ね着', 'a soft, loose layered natural look in muted colors', 'mori style, loose natural layers'],
  ['wt_classic', 'クラシカル（フリルとレース）', 'フリルとレースのクラシカルなワンピース（ひざ下丈）', 'a classical frilled lace dress, below the knee', 'classical lace dress, below knee'],
  ['wt_marine', 'マリン', 'ボーダーと紺のマリンルック', 'a nautical look with stripes and navy', 'nautical fashion, stripes, navy'],
  ['wt_rock', 'ロック', 'レザーと黒のロックなファッション', 'rock-style fashion with leather and black', 'rock fashion, leather, black'],
  ['wt_genderless', 'ジェンダーレス', '性別にとらわれないジェンダーレスなファッション', 'gender-neutral fashion', 'genderless fashion'],
  # 仮装・衣装
  ['wt_maid', 'メイド服（ひざ下丈）', 'クラシカルなメイド服（ひざ下丈のワンピース、白いエプロン、ヘッドドレス）', 'a classic maid uniform: a below-the-knee dress, a white apron and a headdress', 'classic maid outfit, long skirt, white apron'],
  ['wt_butler', '執事の服', '執事の燕尾服と白い手袋', 'a butler’s tailcoat and white gloves', 'butler tailcoat, white gloves'],
  ['wt_cheer', 'チアリーダー（スカート）', 'チアリーダーのユニフォーム（そろいの上着と、下にショートパンツをはいたプリーツスカート）', 'a cheerleading uniform: a matching top and a pleated skirt worn over shorts', 'cheerleader uniform'],
  ['wt_cheerm', 'チアリーダー（パンツ）', 'チアリーダーのユニフォーム（そろいのシャツとパンツ）', 'a cheerleading uniform with a matching shirt and trousers', 'cheer uniform, trousers'],
  ['wt_bunny', 'バニーの衣装（ステージ）', 'ステージ用のバニーの衣装（うさぎの耳のカチューシャ、蝶ネクタイ、カフス、黒いタイツ）', 'a stage bunny costume with a bunny-ear headband, a bow tie, cuffs and black tights', 'bunny costume, bunny ears headband, bow tie'],
  ['wt_idol', 'アイドルの衣装', 'アイドルのステージ衣装（フリルとリボン、ひざ丈）', 'an idol stage costume with frills and ribbons, knee-length', 'idol stage costume'],
  ['wt_kpop', 'K-POP 風のステージ衣装', 'K-POP のような、そろいのきらめくステージ衣装', 'a K-pop style coordinated stage outfit with shimmering fabric', 'kpop stage outfit'],
  ['wt_magician', '手品師', 'シルクハットと燕尾服の手品師の衣装', 'a stage magician’s top hat and tailcoat', 'magician costume, top hat'],
  ['wt_pirate', '海賊', '海賊の衣装（ロングコートと帽子）', 'a pirate costume with a long coat and a tricorn hat', 'pirate costume'],
  ['wt_cowboy', 'カウボーイ', 'カウボーイの服（ハットとブーツ）', 'a cowboy outfit with a hat and boots', 'cowboy outfit'],
  ['wt_prince', '王子さまの衣装', '王子さまのような衣装（金のかざりの上着とマント）', 'a prince-like costume with a gold-trimmed jacket and a cape', 'prince costume'],
  ['wt_princess', 'お姫さまのドレス', 'お姫さまのような長いドレス', 'a long princess-style ball gown', 'princess ball gown'],
  ['wt_detective', '探偵風', '探偵風のコートと帽子', 'a classic detective look with a long coat and a deerstalker-style hat', 'detective outfit, trench coat'],
  ['wt_vampire', '吸血鬼の仮装', 'マントの吸血鬼の仮装', 'a vampire costume with a high-collared cape', 'vampire costume, cape'],
  ['wt_angel', '天使の仮装', '白い服と羽の天使の仮装', 'an angel costume with white clothes and feathered wings', 'angel costume, white wings'],
  ['wt_onesie', '動物の着ぐるみパジャマ', 'フードつきの動物の着ぐるみパジャマ', 'a cozy animal onesie with a hood', 'animal onesie'],
  # 水着・ビーチ
  ['wt_sw_one', 'ワンピースの水着', 'シンプルなワンピースの水着', 'a simple one-piece swimsuit', 'one-piece swimsuit'],
  ['wt_sw_bikini', 'ビキニ', 'ビキニの水着', 'a bikini swimsuit', 'bikini'],
  ['wt_sw_pareo', '水着とパレオ', '水着と、腰に巻いたパレオ', 'a swimsuit with a sarong wrapped at the waist', 'swimsuit, sarong'],
  ['wt_sw_cover', '水着とラッシュパーカー', '水着と、上にはおったラッシュパーカー', 'a swimsuit with a rash-guard hoodie over it', 'swimsuit, rash guard hoodie'],
  ['wt_sw_rash', 'ラッシュガード（長そで）', '長そでのラッシュガードとサーフパンツ', 'a long-sleeve rash guard and board shorts', 'rash guard, board shorts'],
  ['wt_sw_trunks', 'サーフパンツ（男性の水着）', 'サーフパンツ（男性の水着）', 'board shorts (men’s swimwear)', 'board shorts'],
  ['wt_sw_comp', '競泳水着', '競泳用の水着とスイムキャップ', 'a competitive swimsuit with a swim cap', 'competitive swimsuit, swim cap'],
  ['wt_sw_wet', 'ウェットスーツ', 'ウェットスーツ', 'a full wetsuit', 'wetsuit'],
  # スポーツのユニフォーム
  ['wt_sp_tennis', 'テニスウェア', 'テニスウェア', 'tennis wear', 'tennis wear'],
  ['wt_sp_golf', 'ゴルフウェア', 'ゴルフウェア', 'golf wear', 'golf wear'],
  ['wt_sp_base', '野球のユニフォーム', '野球のユニフォームと帽子', 'a baseball uniform and cap', 'baseball uniform'],
  ['wt_sp_soccer', 'サッカーのユニフォーム', 'サッカーのユニフォーム', 'a soccer uniform', 'soccer uniform'],
  ['wt_sp_basket', 'バスケットボールのユニフォーム', 'バスケットボールのユニフォーム', 'a basketball uniform', 'basketball uniform'],
  ['wt_sp_run', 'ランニングウェア', 'ランニングウェア', 'running gear', 'running wear'],
  ['wt_sp_cycle', 'サイクルジャージ', 'サイクルジャージとヘルメット', 'a cycling jersey and helmet', 'cycling jersey'],
  ['wt_sp_ski', 'スキーウェア', 'スキーウェアとゴーグル', 'ski wear with goggles', 'ski wear, goggles'],
  ['wt_sp_climb', 'クライミング', 'クライミングの服と装備', 'climbing clothes and gear', 'climbing gear'],
  ['wt_sp_dance', 'ダンスの練習着', '動きやすいダンスの練習着', 'comfortable dance practice wear', 'dance practice wear'],
  ['wt_sp_ballet', 'バレエのレッスン着', 'バレエのレッスン着（レオタードと巻きスカート）', 'ballet practice wear with a leotard and a wrap skirt', 'ballet practice wear'],
  ['wt_sp_figure', 'フィギュアスケートの衣装', '長そでのフィギュアスケートの衣装', 'a long-sleeve figure skating costume', 'figure skating costume'],
  ['wt_sp_judo', '柔道着', '柔道着と帯', 'a judo gi with a belt', 'judo gi'],
  ['wt_sp_karate', '空手着', '空手着と帯', 'a karate gi with a belt', 'karate gi'],
  ['wt_sp_kendo', '剣道の防具', '剣道の防具と竹刀', 'kendo armor with a bamboo sword', 'kendo armor, shinai'],
  ['wt_sp_kyudo', '弓道着', '弓道着（白い上衣と袴）', 'kyudo attire with a white top and hakama', 'kyudo attire'],
  ['wt_sp_box', 'ボクシングの練習着', 'ボクシングの練習着とグローブ', 'boxing training wear with gloves', 'boxing gear'],
  ['wt_sp_horse', '乗馬の服', '乗馬の服（ジャケットとブーツ）', 'equestrian riding clothes with a jacket and boots', 'equestrian outfit'],
  ['wt_sp_race', 'レーシングスーツ', 'モータースポーツのレーシングスーツ', 'a motorsport racing suit', 'racing suit'],
  # 和装・世界の民族衣装
  ['wt_furisode', '振袖', '華やかな振袖', 'a vibrant long-sleeved furisode kimono', 'furisode kimono'],
  ['wt_miko', '巫女の装束', '巫女の装束（白い着物と緋袴）', 'a Shinto shrine maiden’s attire with a white kimono top and red hakama', 'miko attire, red hakama'],
  ['wt_happi', '祭りのはっぴ', '祭りのはっぴとはちまき', 'a festival happi coat and a headband', 'happi coat'],
  ['wt_ryuso', '琉装', '琉装（沖縄の伝統的な衣装）', 'traditional Ryukyuan clothing from Okinawa', 'ryukyu traditional clothing'],
  ['wt_hanbok', '韓服', '韓服（チマチョゴリなど）', 'a traditional Korean hanbok', 'hanbok'],
  ['wt_china', 'チャイナドレス（ひざ下丈）', 'ひざ下丈のチャイナドレス', 'a below-the-knee qipao (cheongsam)', 'qipao, below knee'],
  ['wt_aodai', 'アオザイ', 'ベトナムのアオザイ', 'a Vietnamese ao dai', 'ao dai'],
  ['wt_sari', 'サリー', 'インドのサリー', 'an Indian sari', 'sari'],
  ['wt_dirndl', 'ディアンドル', 'ドイツやオーストリアのディアンドル', 'a German or Austrian dirndl', 'dirndl'],
  ['wt_kilt', 'キルト', 'スコットランドのキルト', 'a Scottish kilt', 'kilt'],
  ['wt_flamenco', 'フラメンコの衣装', 'すそが広がるフラメンコの衣装', 'a flamenco dress with a ruffled flared hem', 'flamenco dress'],
  ['wt_muumuu', 'ムームー', 'ハワイのムームー', 'a Hawaiian muumuu', 'muumuu'],
])
_fo('wtheme', ['wt_jirai', 'wt_ryosan', 'wt_gal', 'wt_classic', 'wt_maid', 'wt_cheer', 'wt_bunny', 'wt_princess', 'wt_sw_one', 'wt_sw_bikini', 'wt_sw_pareo', 'wt_furisode', 'wt_miko', 'wt_china', 'wt_aodai', 'wt_sari', 'wt_dirndl', 'wt_flamenco', 'wt_muumuu', 'wt_sp_ballet'])
_mo('wtheme', ['wt_jiraim', 'wt_sw_trunks', 'wt_butler'])
_order('wtheme', [('仕事', ['wt_suit', 'wt_bc', 'wt_office', 'wt_work']),
  ('ふだん', ['wt_casual', 'wt_smart', 'wt_fem', 'wt_natural', 'wt_trad', 'wt_amekaji', 'wt_used', 'wt_minimal', 'wt_room', 'wt_pajama']),
  ('ファッションの系統', ['wt_street', 'wt_sportmix', 'wt_tech', 'wt_mode', 'wt_boho', 'wt_vintage', 'wt_punk', 'wt_gothic', 'wt_artist', 'wt_jirai', 'wt_jiraim', 'wt_ryosan', 'wt_gal', 'wt_harajuku', 'wt_korean', 'wt_y2k', 'wt_cityboy', 'wt_visual', 'wt_hiphop', 'wt_skate', 'wt_ivy', 'wt_mori', 'wt_classic', 'wt_marine', 'wt_rock', 'wt_genderless']),
  ('おでかけ・式', ['wt_outdoor', 'wt_resort', 'wt_formal', 'wt_guest', 'wt_wdress', 'wt_tux']),
  ('水着・ビーチ', ['wt_sw_one', 'wt_sw_bikini', 'wt_sw_pareo', 'wt_sw_cover', 'wt_sw_rash', 'wt_sw_trunks', 'wt_sw_comp', 'wt_sw_wet']),
  ('スポーツ', ['wt_sport', 'wt_sp_tennis', 'wt_sp_golf', 'wt_sp_base', 'wt_sp_soccer', 'wt_sp_basket', 'wt_sp_run', 'wt_sp_cycle', 'wt_sp_ski', 'wt_sp_climb', 'wt_sp_dance', 'wt_sp_ballet', 'wt_sp_figure', 'wt_sp_judo', 'wt_sp_karate', 'wt_sp_kendo', 'wt_sp_kyudo', 'wt_sp_box', 'wt_sp_horse', 'wt_sp_race']),
  ('ステージ・衣装', ['wt_stage', 'wt_idol', 'wt_kpop', 'wt_maid', 'wt_butler', 'wt_cheer', 'wt_cheerm', 'wt_bunny', 'wt_magician', 'wt_pirate', 'wt_cowboy', 'wt_prince', 'wt_princess', 'wt_detective', 'wt_onesie']),
  ('和装・時代', ['wt_kimono', 'wt_furisode', 'wt_yukata', 'wt_hakama', 'wt_jinbei', 'wt_happi', 'wt_miko', 'wt_ryuso', 'wt_wamod', 'wt_taisho', 'wt_showa', 'wt_edo', 'wt_victoria']),
  ('世界の民族衣装', ['wt_hanbok', 'wt_china', 'wt_aodai', 'wt_sari', 'wt_dirndl', 'wt_kilt', 'wt_flamenco', 'wt_muumuu']),
  ('行事・空想', ['wt_halloween', 'wt_vampire', 'wt_angel', 'wt_santa', 'wt_fantasy', 'wt_sf', 'wt_steam', 'wt_ninja', 'wt_samurai', 'wt_hero'])])

# 足もと（靴下・タイツ）
_new(dict(k='legw', t='足もと（靴下・タイツ）', one=True, on=P, sec='wear', opts=[
  ['lw_ankle', 'くるぶし丈の靴下', 'くるぶし丈の靴下', 'ankle socks', 'ankle socks'], ['lw_crew', '白いソックス', '白いクルーソックス', 'white crew socks', 'white crew socks'],
  ['lw_high', 'ハイソックス', 'ひざ下のハイソックス', 'knee-high socks', 'knee high socks'], ['lw_tights', '黒いタイツ', '黒いタイツ', 'black opaque tights', 'black tights'],
  ['lw_sheer', 'ストッキング', '肌の色のストッキング', 'sheer nude stockings', 'sheer stockings'], ['lw_lace', 'レースのソックス', 'フリルとレースのソックス', 'frilled lace socks', 'lace socks'],
  ['lw_leg', 'レギンス', 'レギンス', 'leggings', 'leggings'], ['lw_tabi', '足袋', '白い足袋', 'white tabi socks', 'tabi socks'],
  ['lw_wool', '厚手のウールの靴下', '厚手のウールの靴下', 'thick wool socks', 'wool socks']]))
_insert_after('wear', 'shoes', ['legw'])

_ext('hacc', [['hk_headdress', 'フリルのヘッドドレス', 'フリルのヘッドドレス', 'a frilled headdress', 'frilled headdress'],
  ['hk_bigrib', '大きなリボン', '頭に大きなリボン', 'a large hair bow', 'large hair bow'], ['hk_catear', 'ねこ耳のカチューシャ', 'ねこ耳のカチューシャ', 'a cat-ear headband', 'cat ear headband'],
  ['hk_bunnyear', 'うさぎ耳のカチューシャ', 'うさぎ耳のカチューシャ', 'a bunny-ear headband', 'bunny ear headband'], ['hk_tiara', 'ティアラ', '小さなティアラ', 'a small tiara', 'tiara'],
  ['hk_hachi', 'はちまき', 'はちまき', 'a hachimaki headband', 'hachimaki'], ['hk_visor', 'サンバイザー', 'サンバイザー', 'a sun visor', 'sun visor']])
_ext('acc', [['ac_sunglass', 'サングラス', 'サングラス', 'sunglasses', 'sunglasses'], ['ac_choker', 'チョーカー', '細いチョーカー', 'a thin choker necklace', 'choker'],
  ['ac_blackmask', '黒いマスク', '黒いマスク', 'a black face mask', 'black face mask'], ['ac_heartbag', 'ハートのバッグ', 'ハートの形の小さなバッグ', 'a small heart-shaped bag', 'heart shaped bag'],
  ['ac_wgloves', '白い手袋', '白い手袋', 'white gloves', 'white gloves'], ['ac_wristband', 'リストバンド', 'リストバンド', 'sweatbands on the wrists', 'wristband'],
  ['ac_lei', 'レイ（花の首かざり）', '花のレイ', 'a flower lei', 'flower lei'], ['ac_sash', 'たすき', '肩からかけたたすき', 'a sash across the chest', 'sash'],
  ['ac_goggles', 'スイムゴーグル', '頭にのせたスイムゴーグル', 'swim goggles pushed up on the head', 'swim goggles'], ['ac_penl', '光るペンライト', '光るペンライト', 'a glowing penlight', 'penlight']])
_ext('item', [['i_pompom', 'ポンポン', 'チアのポンポン', 'cheer pom-poms', 'pom poms'], ['i_tray', 'トレー（紅茶）', '紅茶をのせたトレー', 'a tray with a tea set', 'tray with tea set'],
  ['i_beachball', 'ビーチボール', 'ビーチボール', 'a beach ball', 'beach ball'], ['i_float', '浮き輪', '浮き輪', 'a swim ring', 'swim ring'],
  ['i_surf', 'サーフボード', 'サーフボード', 'a surfboard', 'surfboard'], ['i_parasol', '日傘', '日傘', 'a parasol', 'parasol'],
  ['i_sensu', '扇子', '扇子', 'a folding fan', 'folding fan'], ['i_golf', 'ゴルフクラブ', 'ゴルフクラブ', 'a golf club', 'golf club'],
  ['i_bat', 'バット', '野球のバット', 'a baseball bat', 'baseball bat'], ['i_skate', 'スケートボード', 'スケートボード', 'a skateboard', 'skateboard'],
  ['i_plush', 'ぬいぐるみ', 'ぬいぐるみ', 'a plush toy', 'plush toy'], ['i_wand', '魔法の杖', '魔法の杖', 'a magic wand', 'magic wand'],
  ['i_pumpkin', 'かぼちゃのランタン', 'かぼちゃのランタン', 'a jack-o’-lantern', 'jack o lantern'], ['i_bento', 'お弁当', 'お弁当', 'a bento lunch box', 'bento box'],
  ['i_teacup', 'ティーカップ', 'ティーカップ', 'a teacup', 'teacup'], ['i_crepe', 'クレープ', 'クレープ', 'a crepe', 'crepe'],
  ['i_bubble', 'タピオカのドリンク', 'タピオカのドリンク', 'a bubble tea', 'bubble tea'], ['i_cam2', 'インスタントカメラ', 'インスタントカメラ', 'an instant camera', 'instant camera'],
  ['i_shinai', '竹刀', '竹刀', 'a bamboo kendo sword', 'shinai'], ['i_bow', '弓', '和弓', 'a Japanese longbow', 'yumi bow']])
_ext('pose', [['p_kime', '決めポーズ', '片手を腰に当てて決めポーズをしている', 'striking a confident signature pose with one hand on the hip', 'signature pose'],
  ['p_model', 'モデル立ち', 'モデルのように片足を前に出して立っている', 'standing like a fashion model with one foot forward', 'model pose'],
  ['p_heart', '指でハート', '指でハートを作っている', 'making a finger heart', 'finger heart'], ['p_hheart', '両手でハート', '両手でハートの形を作っている', 'making a heart shape with both hands', 'hand heart'],
  ['p_curtsey', 'すそをつまんでおじぎ', 'スカートのすそを軽くつまんで、ていねいにおじぎしている', 'giving a polite curtsy while lightly holding the hem of the skirt', 'curtsy'],
  ['p_tray', 'トレーを持つ', 'トレーを両手で持っている', 'holding a tray with both hands', 'holding tray'],
  ['p_cheerup', 'ポンポンを掲げる', '両手のポンポンを高く掲げて応援している', 'cheering with pom-poms raised high', 'cheering, pom poms raised'],
  ['p_swim', '泳ぐ', '水の中を泳いでいる', 'swimming through the water', 'swimming'], ['p_splash', '水しぶきを上げる', '水しぶきを上げて遊んでいる', 'splashing water playfully', 'splashing water'],
  ['p_beachsit', '砂浜に座る', '砂浜に座ってひざをかかえている', 'sitting on the sand hugging their knees', 'sitting on beach'], ['p_surf', '波に乗る', 'サーフボードで波に乗っている', 'riding a wave on a surfboard', 'surfing'],
  ['p_float', '浮き輪で浮かぶ', '浮き輪で水に浮かんでいる', 'floating on a swim ring', 'floating on swim ring'],
  ['p_swing', 'ラケットやバットを振る', 'ラケットやバットを大きく振っている', 'taking a big swing with a racket or bat', 'swinging'],
  ['p_throw', 'ボールを投げる', 'ボールを投げている', 'throwing a ball', 'throwing ball'], ['p_kick', 'ボールをける', 'ボールをけっている', 'kicking a ball', 'kicking ball'],
  ['p_shoot', 'シュートする', 'バスケットボールのシュートをしている', 'shooting a basketball', 'basketball shot'],
  ['p_kamae', '構える', '竹刀や道具を構えている', 'in a ready stance holding their equipment', 'ready stance'],
  ['p_ballet', 'バレエのポーズ', 'バレエのポーズをとっている', 'holding a graceful ballet pose', 'ballet pose'],
  ['p_skate', 'スケートボードに乗る', 'スケートボードに乗っている', 'riding a skateboard', 'skateboarding'],
  ['p_lookback', '振り向いて笑う', '振り向いて笑いかけている', 'looking back over the shoulder with a smile', 'looking back smiling'],
  ['p_hold2', '小物を顔の横に', '小物を顔の横に持っている', 'holding a small item up next to the face', 'holding item near face'],
  ['p_tea', '紅茶を注ぐ', 'ポットから紅茶を注いでいる', 'pouring tea from a teapot', 'pouring tea']])
_order('pose', [('立つ', ['p_stand', 'p_contra', 'p_arms', 'p_hip', 'p_pocket', 'p_lean', 'p_deskl', 'p_kime', 'p_model']),
  ('座る・くつろぐ', ['p_sit', 'p_cross', 'p_floor', 'p_stairs', 'p_squat', 'p_kneel', 'p_relax', 'p_nap', 'p_beachsit']),
  ('動く', ['p_walk', 'p_coffeewalk', 'p_run', 'p_jump', 'p_armsup', 'p_stretch', 'p_dance', 'p_bike', 'p_hike', 'p_umb', 'p_skate', 'p_lookback']),
  ('あいさつ・気持ち', ['p_lookup', 'p_window', 'p_wave', 'p_point', 'p_bow', 'p_curtsey', 'p_shake', 'p_high5', 'p_hug', 'p_toast', 'p_clap', 'p_cheer', 'p_heart', 'p_hheart', 'p_think']),
  ('仕事', ['p_talk', 'p_pc', 'p_write', 'p_explain', 'p_present2', 'p_phone', 'p_carry', 'p_check', 'p_scan', 'p_drive', 'p_tray', 'p_tea']),
  ('暮らし・趣味', ['p_read', 'p_cup', 'p_eat', 'p_cook', 'p_selfie', 'p_photo', 'p_guitar', 'p_sing', 'p_paint', 'p_water', 'p_shopbag', 'p_pet', 'p_hold2', 'p_yoga', 'p_breath']),
  ('スポーツ・水辺', ['p_cheerup', 'p_swing', 'p_throw', 'p_kick', 'p_shoot', 'p_kamae', 'p_ballet', 'p_swim', 'p_splash', 'p_surf', 'p_float'])])
_ext('scene', [['sc_beach', '海で遊ぶ', '海辺で遊んでいる場面', 'a scene of playing at the seaside', 'playing at the beach'], ['sc_pool', 'プールで遊ぶ', 'プールで遊んでいる場面', 'a scene of having fun at a pool', 'pool fun'],
  ['sc_nightpool', 'ナイトプール', '夜のプールで過ごしている場面', 'a scene at a night pool', 'night pool'], ['sc_swim', '水泳', '泳いでいる場面', 'a swimming scene', 'swimming'],
  ['sc_cheer', '応援する', '声をそろえて応援している場面', 'a scene of cheering on a team', 'cheering'], ['sc_idol', 'ステージで歌って踊る', 'ステージで歌って踊っている場面', 'a scene of singing and dancing on stage', 'stage performance'],
  ['sc_live', 'ライブで盛り上がる', 'ライブで盛り上がっている場面', 'a scene of enjoying a live concert', 'concert crowd'], ['sc_cosplay', 'コスプレの撮影', 'コスプレの撮影をしている場面', 'a cosplay photo shoot scene', 'cosplay photoshoot'],
  ['sc_photoshoot', 'ポートレートの撮影会', 'ポートレートの撮影会の場面', 'a portrait photo session', 'portrait photoshoot'], ['sc_dance', 'ダンスの練習', 'ダンスの練習をしている場面', 'a dance practice scene', 'dance practice'],
  ['sc_conceptcafe', 'コンセプトカフェで接客', 'コンセプトカフェで接客している場面', 'a scene of serving guests at a themed cafe', 'themed cafe service'],
  ['sc_teaparty', 'アフタヌーンティー', 'アフタヌーンティーを楽しむ場面', 'an afternoon tea scene', 'afternoon tea'], ['sc_marathon', 'マラソン大会', 'マラソン大会を走っている場面', 'a scene of running in a marathon', 'marathon'],
  ['sc_baseball', '野球', '野球をしている場面', 'a baseball game scene', 'baseball'], ['sc_basket', 'バスケットボール', 'バスケットボールをしている場面', 'a basketball game scene', 'basketball'],
  ['sc_martial', '武道の稽古', '道場で武道の稽古をしている場面', 'a martial arts practice scene in a dojo', 'martial arts practice'], ['sc_skate', 'スケートボード', 'スケートボードで遊んでいる場面', 'a skateboarding scene', 'skateboarding'],
  ['sc_arcade', 'ゲームセンター', 'ゲームセンターで遊んでいる場面', 'a scene at a game arcade', 'arcade'], ['sc_flea', 'フリーマーケット', 'フリーマーケットの場面', 'a flea market scene', 'flea market'],
  ['sc_coming', '成人式', '成人式の場面', 'a Coming of Age Day ceremony scene', 'coming of age ceremony'], ['sc_snowplay', '雪遊び', '雪遊びをしている場面', 'a scene of playing in the snow', 'playing in snow'],
  ['sc_baking', 'お菓子づくり', 'お菓子を作っている場面', 'a scene of baking sweets', 'baking'], ['sc_diy', 'DIY', 'DIY をしている場面', 'a DIY project scene', 'diy'],
  ['sc_moving', '引っ越し', '引っ越しの荷ほどきをしている場面', 'a scene of unpacking after moving', 'moving house'], ['sc_streamer', '配信する', '配信をしている場面', 'a scene of live streaming from a desk setup', 'live streaming']])
_ext('bg', [['b_pool', 'プール', 'プールサイド', 'by a swimming pool', 'poolside'], ['b_nightpool', 'ナイトプール', 'ライトアップされた夜のプール', 'at an illuminated night pool', 'night pool'],
  ['b_beachhouse', '海の家', '海の家', 'at a seaside beach hut', 'beach hut'], ['b_kissa', '昔ながらの喫茶店', '昔ながらの喫茶店', 'in an old-fashioned Japanese coffee shop', 'retro kissaten'],
  ['b_mansion', '洋館の広間', '洋館の広間', 'in the hall of a Western-style mansion', 'mansion hall'], ['b_ballroom', '舞踏会の広間', 'シャンデリアのある舞踏会の広間', 'in a ballroom with chandeliers', 'ballroom'],
  ['b_stadium', 'スタジアム', 'スタジアム', 'in a stadium', 'stadium'], ['b_gymfloor', '体育館', '体育館', 'in an indoor sports arena', 'indoor arena'],
  ['b_court', 'テニスコート', 'テニスコート', 'on a tennis court', 'tennis court'], ['b_golf', 'ゴルフ場', 'ゴルフ場', 'on a golf course', 'golf course'],
  ['b_rink', 'スケートリンク', 'スケートリンク', 'at an ice rink', 'ice rink'], ['b_dojo', '道場', '木の床の道場', 'in a wooden-floored dojo', 'dojo'],
  ['b_dancest', 'ダンススタジオ', '鏡のあるダンススタジオ', 'in a dance studio with mirrors', 'dance studio'], ['b_harajuku', 'にぎやかな原宿の通り', 'にぎやかな原宿の通り', 'on a lively Harajuku street', 'harajuku street'],
  ['b_neon', 'ネオン街', 'ネオンが光る夜の繁華街', 'in a neon-lit nightlife district', 'neon street'], ['b_arcade', 'ゲームセンター', 'ゲームセンター', 'in a game arcade', 'arcade'],
  ['b_karaoke', 'カラオケの部屋', 'カラオケの部屋', 'in a karaoke room', 'karaoke room'], ['b_bar', 'バー', '落ち着いたバー', 'in a quiet bar', 'bar'],
  ['b_lounge', 'ホテルのラウンジ', 'ホテルのラウンジ', 'in a hotel lounge', 'hotel lounge'], ['b_temple', 'お寺', 'お寺の境内', 'at a Buddhist temple', 'temple'],
  ['b_jcastle', '日本の城', '日本の城', 'in front of a Japanese castle', 'japanese castle'], ['b_alley', '路地裏', '細い路地裏', 'in a narrow back alley', 'back alley'],
  ['b_conv', 'コンビニ', 'コンビニの前', 'in front of a convenience store', 'convenience store'], ['b_market', '市場', 'にぎやかな市場', 'in a bustling market', 'market'],
  ['b_waterfall', '滝', '滝のそば', 'by a waterfall', 'waterfall'], ['b_desert', '砂漠', '砂漠', 'in a desert', 'desert'],
  ['b_jungle', '南国の森', '南国の森', 'in a tropical jungle', 'tropical jungle'], ['b_bridge', '橋の上', '川にかかる橋の上', 'on a bridge over a river', 'bridge'], ['b_show', 'ショーのステージ', '照明が当たるショーのステージ', 'on a show stage under stage lights', 'show stage, stage lights']])
_order('bg', [('仕事', ['b_office', 'b_meet', 'b_class', 'b_cowork', 'b_homeoffice', 'b_lobby', 'b_factory', 'b_ware', 'b_constr', 'b_lab', 'b_server', 'b_shop', 'b_proktchn', 'b_hosp', 'b_farm', 'b_stage']),
  ('暮らし', ['b_home', 'b_kitchen', 'b_dining', 'b_bedroom', 'b_window', 'b_balcony', 'b_yard', 'b_cafe', 'b_kissa', 'b_lib', 'b_gym', 'b_night', 'b_cabin', 'b_conv']),
  ('街・おでかけ', ['b_city', 'b_harajuku', 'b_neon', 'b_alley', 'b_market', 'b_bridge', 'b_station', 'b_train', 'b_car', 'b_airport', 'b_plane', 'b_road', 'b_country', 'b_park', 'b_amuse', 'b_aqua', 'b_zoo', 'b_museum', 'b_cinema', 'b_live', 'b_show', 'b_arcade', 'b_karaoke', 'b_bar', 'b_lounge', 'b_roof']),
  ('スポーツ', ['b_stadium', 'b_gymfloor', 'b_court', 'b_golf', 'b_rink', 'b_dojo', 'b_dancest']),
  ('和・旅', ['b_shrine', 'b_temple', 'b_jcastle', 'b_garden', 'b_onsen', 'b_matsuri', 'b_hanabi', 'b_camp', 'b_ski', 'b_euro', 'b_nightmkt', 'b_chapel', 'b_mansion', 'b_ballroom']),
  ('海・水辺', ['b_resort', 'b_sea', 'b_beach', 'b_beachhouse', 'b_pool', 'b_nightpool', 'b_lake', 'b_waterfall', 'b_undersea']),
  ('自然', ['b_forest', 'b_jungle', 'b_sakura', 'b_momiji', 'b_fflower', 'b_mount', 'b_snow', 'b_desert']),
  ('空想・背景だけ', ['b_clouds', 'b_fantasy', 'b_castle', 'b_maglib', 'b_future', 'b_space', 'b_station2', 'b_dream', 'b_studio', 'b_plain', 'b_grad', 'b_bokeh'])])
_ext('event', [['ev_coming', '成人式', '成人式の日', 'on Coming of Age Day', 'coming of age day'], ['ev_white', 'ホワイトデー', 'ホワイトデー', 'on White Day', 'white day'],
  ['ev_easter', 'イースター', 'イースター', 'at Easter', 'easter'], ['ev_obon', 'お盆', 'お盆の帰省', 'during the Obon summer holidays', 'obon'],
  ['ev_keiro', '敬老の日', '敬老の日', 'on Respect for the Aged Day', 'respect for the aged day'], ['ev_anniv', '記念日', 'ふたりの記念日', 'on a special anniversary', 'anniversary'],
  ['ev_retire', '退職のお祝い', '退職のお祝い', 'at a retirement celebration', 'retirement party'], ['ev_bonen', '忘年会', '忘年会', 'at a year-end party', 'year end party']])
_ext('purpose', [['pu_coord', 'コーデの見本', '服のコーディネートの見本。服の形と色がよく分かるように', 'an outfit reference that clearly shows the shapes and colors of the clothes', 'outfit reference'],
  ['pu_hairc', 'ヘアカタログ', '美容室のヘアカタログ。髪型の形と質感がよく分かるように', 'a hair salon catalog image that clearly shows the cut and texture', 'hairstyle catalog'],
  ['pu_nailc', 'ネイルの見本', 'ネイルの見本。指先がはっきり分かるように', 'a nail design sample with the fingertips clearly visible', 'nail sample'],
  ['pu_cosref', 'コスプレの衣装の参考', 'コスプレの衣装の参考。衣装の形と細部がよく分かるように', 'a costume reference that clearly shows the shape and details', 'costume reference'],
  ['pu_stream', '配信の立ち絵・サムネイル', '配信に使う立ち絵やサムネイル。背景はすっきりと', 'a streaming avatar or thumbnail with a clean background', 'streaming avatar'],
  ['pu_menu', 'メニュー・料理の写真', 'お店のメニューに使う料理の写真。おいしそうに', 'an appetizing photo for a restaurant menu', 'menu photo'],
  ['pu_pop', '店頭のポップ・チラシ', '店頭のポップやチラシに使う画像。遠くからも目立つように', 'an eye-catching image for a store display or flyer', 'store flyer'],
  ['pu_card', 'カードのイラスト', 'カードゲームのカードに使う絵。主役が中央で目立つように', 'card game artwork with the main subject centered and striking', 'card art']])
_order('purpose', [('仕事・学び', ['pu_slide', 'pu_doc', 'pu_news', 'pu_recruit', 'pu_product', 'pu_ad', 'pu_web', 'pu_event', 'pu_profile', 'pu_report', 'pu_onlinebg', 'pu_menu', 'pu_pop', 'pu_hairc', 'pu_nailc']),
  ('暮らし・SNS', ['pu_icon', 'pu_post', 'pu_story', 'pu_wall', 'pu_pcwall', 'pu_blog', 'pu_thumb', 'pu_memory', 'pu_petmemo', 'pu_room', 'pu_coord', 'pu_stream']),
  ('季節のあいさつ・お祝い', ['pu_nenga', 'pu_summer', 'pu_xmas', 'pu_bday', 'pu_wed', 'pu_bridal', 'pu_thanks', 'pu_invite']),
  ('創作・グッズ', ['pu_cover', 'pu_illust', 'pu_chara', 'pu_cosref', 'pu_card', 'pu_book', 'pu_game', 'pu_sticker', 'pu_goods', 'pu_logo', 'pu_music'])])
_ext('expr', [['e_genki', '元気いっぱい', '元気いっぱいの笑顔', 'a bright, energetic smile', 'energetic smile'], ['e_elegant', '上品', '上品で落ち着いた表情', 'a graceful, composed expression', 'elegant expression'],
  ['e_shout', '声を出す', '声を出して呼びかけている表情', 'calling out with an open mouth', 'shouting cheerfully']])
_ext('style', [['s_cel', 'セル画風（昔のアニメ）', '昔のセル画のアニメのような絵', 'a vintage cel-animation style illustration', 'cel animation, retro anime'],
  ['s_tachie', '立ち絵（アニメ）', 'キャラクターの立ち絵のようなアニメ風の絵', 'an anime-style full-body character standing illustration', 'anime character standing art'],
  ['s_lookbook', 'ルックブック', 'ブランドのルックブックのような写真', 'a brand lookbook photograph', 'lookbook photo']])
_ext('mood', [['m_elegant', '上品', '上品な雰囲気', 'an elegant mood', 'elegant'], ['m_pop', 'ポップ', 'ポップで楽しい雰囲気', 'a poppy, playful mood', 'pop'],
  ['m_summer', '夏らしい', '夏らしい開放的な雰囲気', 'an open, summery mood', 'summer vibe']])

IMG_CARE = ['wt_maid', 'wt_cheer', 'wt_cheerm', 'wt_bunny', 'wt_sw_one', 'wt_sw_bikini', 'wt_sw_pareo', 'wt_sw_cover', 'wt_sw_rash', 'wt_sw_trunks', 'wt_sw_comp', 'wt_sp_ballet', 'wt_sp_figure']
IMG_CARE_NG = {'style': ['s_chibi'], 'prop': ['pr2', 'pr3']}

# ---- 動画 ----
_vext('mvp', [['mp_cheer', 'ポンポンを振って応援する', 'ポンポンを振って応援する', 'cheers, shaking pom-poms'], ['mp_swim', '泳ぐ', '水の中を泳ぐ', 'swims through the water'],
  ['mp_surf', '波に乗る', 'サーフボードで波に乗る', 'rides a wave on a surfboard'], ['mp_splash', '水をかけ合う', '水をかけ合ってはしゃぐ', 'splashes water playfully'],
  ['mp_pour', '紅茶を注ぐ', 'ポットから紅茶を注ぐ', 'pours tea from a teapot'], ['mp_swing', 'ラケットやバットを振る', 'ラケットやバットを大きく振る', 'takes a big swing with a racket or bat'],
  ['mp_kendo', '竹刀で打ちこむ', '竹刀を構えて、すばやく打ちこむ', 'raises the bamboo sword and strikes quickly'], ['mp_sing', '歌う', 'マイクを持って歌う', 'sings into a microphone'],
  ['mp_heart', '指でハートを作る', '指でハートを作る', 'makes a finger heart'], ['mp_curtsey', 'ていねいにおじぎ（すそをつまむ）', 'スカートのすそを軽くつまんで、ていねいにおじぎする', 'gives a polite curtsy'],
  ['mp_skate', 'スケートボードに乗る', 'スケートボードで走る', 'rides a skateboard'], ['mp_kime', '決めポーズ', '決めポーズをする', 'strikes a signature pose'],
  ['mp_hairflip', '髪をかきあげる', '髪をかきあげる', 'sweeps their hair back'], ['mp_catwalk', 'ランウェイを歩く', 'モデルのようにまっすぐ歩く', 'walks like a model on a runway']])
_vext('vamb', [['va_pool', 'プールの水音', 'プールの水音', 'pool water splashing'], ['va_cheer', '歓声', '観客の歓声', 'a cheering crowd'],
  ['va_cup', '食器の音', 'カップとソーサーがふれる音', 'the clink of a teacup and saucer'], ['va_court', 'ボールの音', 'ボールがはずむ音', 'a ball bouncing on the court']])
_vext('vmusic', [['vu_idol', 'アイドルポップ', '明るいアイドルポップ', 'an upbeat idol pop song'], ['vu_kpop', 'K-POP 風のダンス曲', 'K-POP 風のダンス曲', 'a K-pop style dance track'],
  ['vu_edm', 'EDM', '盛り上がる EDM', 'an energetic EDM track'], ['vu_tropical', 'トロピカル', '夏らしいトロピカルな曲', 'a summery tropical house track'],
  ['vu_brass', 'ブラスバンド', '応援のブラスバンド', 'a rousing brass band'], ['vu_classic', 'クラシック', '優雅なクラシック', 'elegant classical music']])
_vext('vpurpose', [['vu_fashion', 'コーデの紹介', '服のコーディネートを紹介する動画', 'A video showcasing an outfit.'], ['vu_cos', 'コスプレの動画', 'コスプレの衣装を見せる動画', 'A video showing off a cosplay costume.'],
  ['vu_sports', 'スポーツの紹介', 'スポーツの魅力を伝える動画', 'A video capturing the excitement of a sport.'], ['vu_stream', '配信のオープニング', '配信のはじめに流す短い動画', 'A short opening clip for a live stream.']])
_vext('vstyle', [['vs_fashion', 'ファッション映像', 'ファッションブランドの映像のような', 'A fashion film'], ['vs_live', 'ライブ映像', 'ライブのステージ映像のような', 'A live concert stage video']])

# ---- おすすめセット（第4版）----
IMG_PRESETS += [
  dict(id='pf_maid', c='create', name='メイド服のポートレート', s=dict(kind='kf', purpose='pu_cosref', ar='a23', style='s_photo', shoot='sp_studio', num='n1', age='g20b', hlen='hl_l', harr='ha_half', hacc=['hk_headdress'], wtheme='wt_maid', legw='lw_tights', shoes='sh_loafer', expr='e_soft', pose='p_curtsey', bg='b_mansion', light='l_win', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_film', mood=['m_elegant'], real=['re_skin', 're_hand'], avoid=['v_text'])),
  dict(id='pf_beach', c='season', name='夏の海辺（水着とラッシュパーカー）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', region='rg_jp', hlen='hl_l', hstyle=['hs_wave'], wtheme='wt_sw_cover', acc=['ac_straw', 'ac_sunglass'], scene='sc_beach', expr='e_laugh', pose='p_walk', bg='b_beach', season='se_sum', time='t_after', light='l_soft', shot='c_full', lens='z_50', tone='o_nat', mood=['m_summer', 'm_fresh'], real=['re_skin', 're_cam'])),
  dict(id='pf_pool', c='season', name='ナイトプールと浮き輪', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n2', rel='rl_friend', age='g20b', wtheme='wt_sw_one', item=['i_float'], scene='sc_nightpool', expr='e_laugh', pose='p_float', bg='b_nightpool', time='t_night', light='l_neon', shot='c_waist', lens='z_35', tone='o_neon', mood=['m_fun', 'm_summer'], real=['re_light', 're_cam'])),
  dict(id='pf_jirai', c='life', name='地雷系ファッション', s=dict(kind='kf', purpose='pu_coord', ar='a34', style='s_photo', shoot='sp_street', num='n1', age='g20a', hlen='hl_l', hstyle=['hs_hime'], bang='bg_full', hcol='hc_bk', hacc=['hk_bigrib'], makeup=['mk_pinkt'], wtheme='wt_jirai', legw='lw_lace', shoes='sh_boots', acc=['ac_choker', 'ac_heartbag'], expr='e_soft', hand=['hd_cheek'], pose='p_stand', bg='b_neon', time='t_night', light='l_neon', shot='c_full', lens='z_50', dof='d_bokeh', tone='o_moody', mood=['m_cute'], real=['re_wear', 're_cam'])),
  dict(id='pf_ryosan', c='life', name='量産型ファッション（カフェ）', s=dict(kind='kf', purpose='pu_coord', ar='a45', style='s_photo', num='n1', age='g20a', hlen='hl_l', hstyle=['hs_yuru'], hcol='hc_br', hacc=['hk_ribbon'], makeup=['mk_pinkt'], wtheme='wt_ryosan', legw='lw_lace', expr='e_smile', pose='p_hold2', item=['i_crepe'], bg='b_cafe', light='l_win', shot='c_knee', lens='z_50', dof='d_bokeh', tone='o_pastel', mood=['m_cute', 'm_pop'], real=['re_skin'])),
  dict(id='pf_cheer', c='life', name='チアリーダーの応援', s=dict(kind='kf', purpose='pu_post', ar='a32', style='s_photo', shoot='sp_sport', num='n3', rel='rl_team', age='g20a', hlen='hl_l', harr='ha_pony', hacc=['hk_bigrib'], wtheme='wt_cheer', shoes='sh_sneak', item=['i_pompom'], scene='sc_cheer', expr='e_genki', pose='p_cheerup', bg='b_stadium', time='t_noon', light='l_hard', shot='c_full', angle='v_low', lens='z_35', motion='mo_freeze', tone='o_vivid', mood=['m_energy'], real=['re_hand', 're_cam'])),
  dict(id='pf_bunny', c='create', name='バニーの衣装（ステージ写真）', s=dict(kind='kf', purpose='pu_cosref', ar='a23', style='s_photo', shoot='sp_studio', num='n1', age='g20b', hlen='hl_l', hstyle=['hs_wave'], hcol='hc_blonde', wtheme='wt_bunny', expr='e_wink', pose='p_kime', bg='b_show', light='l_spot', shot='c_knee', lens='z_85', dof='d_bokeh', tone='o_gold', mood=['m_lux', 'm_elegant'], real=['re_skin', 're_glam'], avoid=['v_text'])),
  dict(id='pf_idol', c='create', name='アイドルのステージ（アニメ風）', s=dict(kind='kf', purpose='pu_illust', ar='a34', style='s_anime', num='n1', age='g20a', prop='pr7', eye='ey_big', hlen='hl_l', harr='ha_half', hcol='hc_pink', hacc=['hk_bigrib'], wtheme='wt_idol', item=['i_mic'], scene='sc_idol', expr='e_genki', pose='p_sing', bg='b_live', light='l_spot', tone='o_vivid', mood=['m_energy', 'm_cute'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pf_china', c='create', name='チャイナドレスと夜市', s=dict(kind='kf', purpose='pu_illust', ar='a23', style='s_cine', num='n1', age='g30', hlen='hl_l', harr='ha_bun', wtheme='wt_china', item=['i_sensu'], expr='e_elegant', facing='fc_34', pose='p_stand', bg='b_nightmkt', time='t_night', light='l_neon', shot='c_knee', lens='z_85', dof='d_bokeh', tone='o_teal', mood=['m_myst'], real=['re_light'])),
  dict(id='pf_furisode', c='season', name='成人式の振袖', s=dict(kind='kf', purpose='pu_memory', ar='a23', style='s_photo', shoot='sp_event', num='n1', age='g20a', region='rg_jp', hlen='hl_l', harr='ha_wa', hacc=['hk_flower'], makeup=['mk_wa'], wtheme='wt_furisode', expr='e_smile', pose='p_stand', bg='b_shrine', event='ev_coming', season='se_win', light='l_soft', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_jp', mood=['m_festive'], real=['re_skin'])),
  dict(id='pf_miko', c='season', name='巫女の装束（お正月）', s=dict(kind='kf', purpose='pu_nenga', ar='a23', style='s_water', num='n1', age='g20b', hlen='hl_l', harr='ha_low', hcol='hc_bk', wtheme='wt_miko', expr='e_soft', pose='p_bow', bg='b_shrine', event='ev_newyear', weather='we_snow', tone='o_jp', mood=['m_festive', 'm_quiet'], avoid=['v_text'])),
  dict(id='pf_hanbok', c='life', name='韓服で宮殿めぐり', s=dict(kind='kf', purpose='pu_memory', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_l', harr='ha_low', wtheme='wt_hanbok', expr='e_smile', pose='p_walk', bg='b_garden', season='se_aut', light='l_soft', shot='c_full', lens='z_50', tone='o_film', mood=['m_elegant'], real=['re_cam'])),
  dict(id='pf_tennis', c='life', name='テニスのワンシーン', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_sport', num='n1', age='g30', build='bd_ath', hlen='hl_m', harr='ha_pony', hacc=['hk_visor'], wtheme='wt_sp_tennis', item=['i_racket'], expr='e_focus', pose='p_swing', bg='b_court', time='t_noon', light='l_hard', shot='c_full', lens='z_200', motion='mo_freeze', tone='o_vivid', mood=['m_energy'], real=['re_hand', 're_cam'])),
  dict(id='pf_ballet', c='create', name='バレエのレッスン', s=dict(kind='kf', purpose='pu_illust', ar='a45', style='s_pastel', num='n1', age='g20b', build='bd_slender', hlen='hl_l', harr='ha_bun', wtheme='wt_sp_ballet', legw='lw_tights', expr='e_calm', pose='p_ballet', bg='b_dancest', light='l_win', tone='o_pastel', mood=['m_elegant', 'm_quiet'])),
  dict(id='pf_harajuku', c='life', name='原宿系のカラフルコーデ', s=dict(kind='kf', purpose='pu_coord', ar='a34', style='s_photo', shoot='sp_street', num='n1', age='g20a', hlen='hl_m', hcol='hc_blue', hacc=['hk_clip'], wtheme='wt_harajuku', acc=['ac_pinbadge'], legw='lw_crew', shoes='sh_hightop', expr='e_genki', pose='p_kime', bg='b_harajuku', light='l_soft', shot='c_full', lens='z_35', tone='o_vivid', mood=['m_pop', 'm_fun'], real=['re_cam'])),
  dict(id='pf_princess', c='create', name='お姫さまのドレス（絵本風）', s=dict(kind='kf', purpose='pu_book', ar='a43', style='s_book', num='n1', age='g20a', hlen='hl_vl', hstyle=['hs_wave'], hcol='hc_blonde', hacc=['hk_tiara'], wtheme='wt_princess', expr='e_smile', pose='p_curtsey', bg='b_ballroom', light='l_warm', tone='o_pastel', mood=['m_dreamy', 'm_romance'], avoid=['v_text'])),
  dict(id='pf_gal', c='life', name='ギャル系の自撮り', s=dict(kind='kf', purpose='pu_icon', ar='a11', style='s_selfie', num='n2', rel='rl_friend', age='g20a', hlen='hl_l', hcol='hc_blonde', makeup=['mk_bold', 'mk_shine'], nail='nl_glitter', wtheme='wt_gal', expr='e_laugh', hand=['hd_peace'], pose='p_selfie', bg='b_city', light='l_flash', tone='o_vivid', mood=['m_fun'], real=['re_phone'])),
  dict(id='pm_butler', c='create', name='執事の紅茶', s=dict(kind='km', purpose='pu_illust', ar='a23', style='s_cine', num='n1', age='g30', hlen='hl_s', hstyle=['hs_back'], wtheme='wt_butler', expr='e_elegant', pose='p_tea', item=['i_teacup'], bg='b_mansion', light='l_win', shot='c_waist', lens='z_85', dof='d_bokeh', tone='o_film', mood=['m_elegant'], real=['re_hand'])),
  dict(id='pm_surf', c='life', name='サーフィン', s=dict(kind='km', purpose='pu_ad', ar='a169', style='s_photo', shoot='sp_sport', num='n1', age='g30', build='bd_ath', skint='st_tan', wtheme='wt_sw_wet', item=['i_surf'], expr='e_focus', pose='p_surf', bg='b_sea', time='t_gold', light='l_back', shot='c_full', lens='z_200', motion='mo_freeze', tone='o_warm', mood=['m_energy', 'm_summer'], real=['re_cam'])),
  dict(id='pm_beach', c='season', name='夏の海辺（ラッシュガード）', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', region='rg_jp', hlen='hl_s', wtheme='wt_sw_rash', acc=['ac_sunglass'], item=['i_beachball'], scene='sc_beach', expr='e_laugh', pose='p_walk', bg='b_beach', season='se_sum', time='t_after', light='l_soft', shot='c_full', lens='z_50', tone='o_nat', mood=['m_summer', 'm_fresh'], real=['re_cam'])),
  dict(id='pm_baseball', c='life', name='野球のバッター', s=dict(kind='km', purpose='pu_post', ar='a32', style='s_photo', shoot='sp_sport', num='n1', age='g20b', build='bd_ath', wtheme='wt_sp_base', item=['i_bat'], expr='e_focus', pose='p_swing', bg='b_stadium', time='t_night', light='l_spot', shot='c_full', lens='z_200', motion='mo_freeze', tone='o_vivid', mood=['m_energy', 'm_tense'], real=['re_hand', 're_cam'])),
  dict(id='pm_kendo', c='create', name='剣道の稽古', s=dict(kind='km', purpose='pu_illust', ar='a169', style='s_cine', num='n2', rel='rl_team', age='g20b', wtheme='wt_sp_kendo', item=['i_shinai'], scene='sc_martial', expr='e_focus', pose='p_kamae', bg='b_dojo', light='l_win', shot='c_full', lens='z_35', tone='o_muted', mood=['m_tense', 'm_quiet'], real=['re_light'])),
  dict(id='pm_kpop', c='create', name='K-POP 風のステージ', s=dict(kind='km', purpose='pu_music', ar='a11', style='s_photo', shoot='sp_edit', num='n1', age='g20b', hlen='hl_m', hstyle=['hs_center'], hcol='hc_ash', wtheme='wt_kpop', acc=['ac_earcuff'], expr='e_cool', pose='p_kime', bg='b_show', light='l_gel', shot='c_waist', lens='z_85', tone='o_neon', mood=['m_cool'], real=['re_skin'])),
  dict(id='pm_jirai', c='life', name='地雷系メンズ', s=dict(kind='km', purpose='pu_coord', ar='a34', style='s_photo', shoot='sp_street', num='n1', age='g20a', hlen='hl_m', hstyle=['hs_wolf'], hcol='hc_bk', wtheme='wt_jiraim', acc=['ac_blackmask', 'ac_chain'], shoes='sh_boots', expr='e_blank', pose='p_lean', bg='b_alley', time='t_night', light='l_neon', shot='c_full', lens='z_35', tone='o_moody', mood=['m_cool'], real=['re_wear', 're_cam'])),
  dict(id='pm_cityboy', c='life', name='シティボーイの街歩き', s=dict(kind='km', purpose='pu_coord', ar='a34', style='s_film', shoot='sp_street', num='n1', age='g20b', hlen='hl_m', hstyle=['hs_center'], wtheme='wt_cityboy', acc=['ac_tote'], shoes='sh_sneak', expr='e_calm', pose='p_walk', bg='b_bridge', time='t_after', light='l_soft', shot='c_full', lens='z_35', tone='o_film', mood=['m_calm'], real=['re_wear', 're_cam'])),
  dict(id='pm_hiphop', c='life', name='屋上でヒップホップダンス', s=dict(kind='km', purpose='pu_thumb', ar='a169', style='s_photo', shoot='sp_sport', num='n1', age='g20b', wtheme='wt_hiphop', acc=['ac_cap'], shoes='sh_hightop', scene='sc_dance', expr='e_cool', pose='p_dance', bg='b_roof', time='t_blue', light='l_rim2', shot='c_full', angle='v_low', lens='z_24', motion='mo_blur', tone='o_cool', mood=['m_energy', 'm_cool'], real=['re_cam'])),
  dict(id='pm_prince', c='create', name='王子さまのキャラクター', s=dict(kind='km', purpose='pu_chara', ar='a34', style='s_tachie', num='n1', age='g20a', prop='pr8', eye='ey_almond', eyecol='ec_bl', hlen='hl_m', hcol='hc_plat', wtheme='wt_prince', expr='e_kind', pose='p_stand', bg='b_plain', light='l_soft', qual=['q_line'], avoid=['v_text'])),
  dict(id='pm_detective', c='create', name='霧の街の探偵', s=dict(kind='km', purpose='pu_cover', ar='a23', style='s_cine', num='n1', age='g40', beard='be_stub', wtheme='wt_detective', item=['i_lantern'], era='er_victoria', expr='e_think', facing='fc_34', pose='p_stand', bg='b_euro', weather='we_fog', time='t_night', light='l_back', pos='ps_l', tone='o_bleach', mood=['m_myst', 'm_tense'], avoid=['v_text'])),
  dict(id='pm_vampire', c='season', name='ハロウィンの吸血鬼', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_cine', num='n1', age='g30', hcol='hc_bk', hstyle=['hs_back'], wtheme='wt_vampire', expr='e_mischief', pose='p_stand', item=['i_pumpkin'], bg='b_castle', event='ev_halloween', time='t_night', light='l_candle', shot='c_waist', tone='o_low', mood=['m_myst', 'm_fun'])),
  dict(id='pm_coming', c='season', name='成人式の羽織袴', s=dict(kind='km', purpose='pu_memory', ar='a23', style='s_photo', shoot='sp_event', num='n1', age='g20a', region='rg_jp', hlen='hl_s', wtheme='wt_hakama', outer='ot_haori', shoes='sh_setta', expr='e_proud', pose='p_stand', bg='b_jcastle', event='ev_coming', season='se_win', light='l_soft', shot='c_full', lens='z_50', dof='d_bokeh', tone='o_jp', mood=['m_festive'])),
  dict(id='pm_happi', c='season', name='祭りのはっぴ', s=dict(kind='km', purpose='pu_event', ar='a45', style='s_photo', num='n3', rel='rl_friend', age='g30', wtheme='wt_happi', hacc=['hk_hachi'], scene='sc_fes', expr='e_shout', pose='p_armsup', bg='b_matsuri', event='ev_natsu', time='t_night', light='l_warm', shot='c_waist', lens='z_24', motion='mo_blur', tone='o_warm', mood=['m_festive', 'm_energy'], real=['re_cam'])),
  dict(id='pm_golf', c='work', name='接待のゴルフ', s=dict(kind='km', purpose='pu_news', ar='a32', style='s_photo', num='n1', age='g50', wtheme='wt_sp_golf', acc=['ac_cap'], item=['i_golf'], expr='e_smile', pose='p_swing', bg='b_golf', time='t_morn', light='l_soft', shot='c_full', lens='z_85', tone='o_nat', mood=['m_fresh'], real=['re_cam'])),
  dict(id='pm_streamer', c='life', name='配信者の机まわり', s=dict(kind='km', purpose='pu_stream', ar='a169', style='s_photo', num='n1', age='g20b', hlen='hl_m', hstyle=['hs_mash'], acc=['ac_hp'], wtheme='wt_street', scene='sc_streamer', expr='e_laugh', pose='p_talk', bg='b_bedroom', time='t_night', light='l_gel', shot='c_waist', lens='z_24', tone='o_neon', mood=['m_fun'], real=['re_life', 're_light'])),
]
VID_PRESETS += [
  dict(id='vf_cheer', c='life', name='チアの応援（スローモーション）', s=dict(kind='kf', vpurpose='vu_sports', vstyle='vs_real', age='g20a', wtheme='wt_cheer', mvp=['mp_cheer', 'mp_jump'], bg='b_stadium', time='t_noon', vshot='vh_full', vangle='va_low', vmove='vm_static', light='l_back', tone='o_vivid', mood=['m_energy'], vpace='vp_slowmo', vaudio=['vo_amb', 'vo_music'], vamb=['va_cheer'], vmusic='vu_brass', vratio='vr_916', vlen='vd_6', vreal=['vr_phys', 'vr_same', 'vr_hand'])),
  dict(id='vf_beach', c='season', name='夏の海辺を走る（水着とラッシュパーカー）', s=dict(kind='kf', vpurpose='vu_sns', vstyle='vs_cine', age='g20b', hlen='hl_l', wtheme='wt_sw_cover', mvp=['mp_run', 'mp_laugh'], bg='b_beach', season='se_sum', time='t_gold', vshot='vh_full', vmove='vm_truck', light='l_back', tone='o_warm', mood=['m_fresh'], vpace='vp_slowmo', vaudio=['vo_amb', 'vo_music'], vamb=['va_wave'], vmusic='vu_tropical', vratio='vr_916', vlen='vd_8', vreal=['vr_phys', 'vr_same'])),
  dict(id='vf_jirai', c='life', name='地雷系コーデの紹介（縦）', s=dict(kind='kf', vpurpose='vu_fashion', vstyle='vs_fashion', age='g20a', hlen='hl_l', hcol='hc_bk', wtheme='wt_jirai', mvp=['mp_catwalk', 'mp_turn', 'mp_heart'], bg='b_neon', time='t_night', vshot='vh_full', vmove='vm_lead', light='l_neon', tone='o_moody', mood=['m_cute'], vaudio=['vo_music'], vmusic='vu_elec', vratio='vr_916', vlen='vd_8', vreal=['vr_same', 'vr_hand'])),
  dict(id='vf_idol', c='create', name='アイドルのステージ', s=dict(kind='kf', vpurpose='vu_mv', vstyle='vs_live', age='g20a', hlen='hl_l', wtheme='wt_idol', mvp=['mp_sing', 'mp_dance', 'mp_kime'], bg='b_live', vshot='vh_full', vmove='vm_crane', light='l_spot', tone='o_vivid', mood=['m_energy'], vaudio=['vo_music', 'vo_amb'], vamb=['va_cheer'], vmusic='vu_idol', vratio='vr_169', vlen='vd_10', vreal=['vr_phys', 'vr_same', 'vr_lip'])),
  dict(id='vf_maid', c='create', name='メイド服でおじぎ', s=dict(kind='kf', vpurpose='vu_cos', vstyle='vs_cine', age='g20b', hlen='hl_l', wtheme='wt_maid', mvp=['mp_curtsey', 'mp_laugh'], bg='b_mansion', vshot='vh_full', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_win', tone='o_film', mood=['m_elegant'], vaudio=['vo_music'], vmusic='vu_classic', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
  dict(id='vm_surf', c='life', name='波に乗るサーファー', s=dict(kind='km', vpurpose='vu_sports', vstyle='vs_cine', age='g30', build='bd_ath', wtheme='wt_sw_wet', mvp=['mp_surf'], bg='b_sea', time='t_gold', vshot='vh_full', vmove='vm_drone', light='l_back', tone='o_warm', mood=['m_epic'], vpace='vp_slowmo', vaudio=['vo_amb'], vamb=['va_wave', 'va_wind'], vratio='vr_169', vlen='vd_8', vreal=['vr_phys', 'vr_blur'])),
  dict(id='vm_kendo', c='create', name='剣道の打ちこみ（スロー）', s=dict(kind='km', vpurpose='vu_sports', vstyle='vs_cine', age='g20b', wtheme='wt_sp_kendo', mvp=['mp_kendo'], bg='b_dojo', vshot='vh_full', vangle='va_low', vmove='vm_static', light='l_win', tone='o_muted', mood=['m_tense'], vpace='vp_slowmo', vaudio=['vo_amb'], vamb=['va_step'], vratio='vr_169', vlen='vd_6', vreal=['vr_phys', 'vr_blur'], vavoid=['vx_music'])),
  dict(id='vm_butler', c='create', name='執事が紅茶を注ぐ', s=dict(kind='km', vpurpose='vu_story', vstyle='vs_cine', age='g30', wtheme='wt_butler', mvp=['mp_pour', 'mp_bow'], bg='b_mansion', vshot='vh_med', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_win', tone='o_film', mood=['m_elegant'], vaudio=['vo_amb', 'vo_music'], vamb=['va_cup'], vmusic='vu_classic', vratio='vr_169', vlen='vd_8', vreal=['vr_hand', 'vr_phys'])),
  dict(id='vm_kpop', c='create', name='K-POP 風のダンス（縦）', s=dict(kind='km', vpurpose='vu_mv', vstyle='vs_dance', age='g20b', wtheme='wt_kpop', mvp=['mp_dance', 'mp_kime'], bg='b_show', vshot='vh_full', vmove='vm_arc', light='l_gel', tone='o_neon', mood=['m_cool', 'm_energy'], vaudio=['vo_music'], vmusic='vu_kpop', vratio='vr_916', vlen='vd_10', vreal=['vr_phys', 'vr_same'])),
]

# 英語の場所に前置詞をつける（in a sandy beach → on a sandy beach など）
_PREP = {'b_resort': 'on a tropical island beach', 'b_sea': 'by the sea', 'b_beach': 'on a sandy beach', 'b_lake': 'by a lake', 'b_road': 'on an open road',
  'b_country': 'on a country road', 'b_roof': 'on a building rooftop', 'b_balcony': 'on a balcony', 'b_station': 'on a train station platform',
  'b_shrine': 'on a shrine approach path', 'b_sakura': 'on a path lined with cherry trees', 'b_momiji': 'on a mountain path in autumn colors',
  'b_matsuri': 'on a street lined with summer festival stalls', 'b_city': 'on a city street', 'b_euro': 'on a cobblestone European street',
  'b_window': 'by a bright window', 'b_dining': 'at a dining table at home', 'b_homeoffice': 'at a home office desk', 'b_stage': 'on a conference stage',
  'b_camp': 'at a campsite', 'b_ski': 'at a snowy ski resort', 'b_airport': 'at an airport', 'b_zoo': 'at a zoo', 'b_amuse': 'at an amusement park', 'b_construction': 'at a construction site', 'b_constr': 'at a construction site', 'b_live': 'at a concert venue'}
for _o in _G['bg']['opts']:
    if _o[0] in _PREP: _o[3] = _PREP[_o[0]]

# =====================================================================
# 第5版：料理・飲み物、乗り物、人物（職業・髪・表情・ポーズ・服）、動物・物・植物・風景・建物・空想・図解、用途を広げる
# =====================================================================
_ext('fdish', [
  # 和食・丼・麺・鍋
  ['fd_sashimi', '刺身', '刺身の盛り合わせ', 'an assorted sashimi platter', 'sashimi platter'], ['fd_kaisendon', '海鮮丼', '海鮮丼', 'a seafood rice bowl (kaisendon)', 'kaisendon'],
  ['fd_chirashi', 'ちらし寿司', 'ちらし寿司', 'colorful chirashi sushi', 'chirashi sushi'], ['fd_inari', 'いなり寿司', 'いなり寿司', 'inari sushi', 'inari sushi'],
  ['fd_kaiseki', '懐石料理', '季節の懐石料理', 'a seasonal kaiseki course', 'kaiseki'], ['fd_tamago', '卵焼き', '卵焼き', 'Japanese rolled omelet (tamagoyaki)', 'tamagoyaki'],
  ['fd_miso', '味噌汁', '味噌汁', 'a bowl of miso soup', 'miso soup'], ['fd_chawan', '茶碗蒸し', '茶碗蒸し', 'chawanmushi savory egg custard', 'chawanmushi'],
  ['fd_nikujaga', '肉じゃが', '肉じゃが', 'nikujaga, simmered meat and potatoes', 'nikujaga'], ['fd_oden', 'おでん', 'おでん', 'a pot of oden', 'oden'],
  ['fd_gyudon', '牛丼', '牛丼', 'a gyudon beef bowl', 'gyudon'], ['fd_oyako', '親子丼', '親子丼', 'an oyakodon chicken and egg bowl', 'oyakodon'],
  ['fd_tendon', '天丼', '天丼', 'a tendon tempura rice bowl', 'tendon'], ['fd_unaju', 'うな重', 'うな重', 'unaju, grilled eel over rice in a lacquered box', 'unaju'],
  ['fd_tsukemen', 'つけ麺', 'つけ麺', 'tsukemen dipping noodles', 'tsukemen'], ['fd_yakisoba', '焼きそば', 'ソース焼きそば', 'yakisoba stir-fried noodles', 'yakisoba'],
  ['fd_somen', 'そうめん', '冷たいそうめん', 'chilled somen noodles', 'somen'], ['fd_sukiyaki', 'すき焼き', 'すき焼き', 'a sukiyaki hot pot', 'sukiyaki'],
  ['fd_shabu', 'しゃぶしゃぶ', 'しゃぶしゃぶ', 'a shabu-shabu hot pot', 'shabu shabu'], ['fd_yakiniku', '焼肉', '網で焼く焼肉', 'yakiniku meat grilling over a charcoal grill', 'yakiniku'],
  ['fd_monja', 'もんじゃ焼き', '鉄板のもんじゃ焼き', 'monjayaki on a hot plate', 'monjayaki'], ['fd_chazuke', 'お茶漬け', 'お茶漬け', 'ochazuke, rice with poured tea', 'ochazuke'],
  # 家庭の味・洋食
  ['fd_korokke', 'コロッケ', 'コロッケ', 'crispy korokke croquettes', 'croquettes'], ['fd_ebifry', 'エビフライ', 'エビフライ', 'fried breaded shrimp', 'fried shrimp'],
  ['fd_gratin', 'グラタン', 'グラタン', 'a bubbling gratin', 'gratin'], ['fd_stew', 'シチュー', 'クリームシチュー', 'a creamy stew', 'cream stew'],
  ['fd_napo', 'ナポリタン', 'ナポリタン', 'spaghetti Napolitan', 'spaghetti napolitan'], ['fd_doria', 'ドリア', 'ドリア', 'a baked rice doria', 'doria'],
  ['fd_rollcab', 'ロールキャベツ', 'ロールキャベツ', 'stuffed cabbage rolls', 'cabbage rolls'], ['fd_omelet', 'オムレツ', 'ふわふわのオムレツ', 'a fluffy omelet', 'omelet'],
  ['fd_sand', 'サンドイッチ', 'サンドイッチ', 'a sandwich', 'sandwich'], ['fd_hotdog', 'ホットドッグ', 'ホットドッグ', 'a hot dog', 'hot dog'],
  ['fd_fries', 'フライドポテト', 'フライドポテト', 'french fries', 'french fries'], ['fd_roastbeef', 'ローストビーフ', 'ローストビーフ', 'sliced roast beef', 'roast beef'],
  ['fd_roastchicken', 'ローストチキン', 'ローストチキン', 'a whole roast chicken', 'roast chicken'], ['fd_risotto', 'リゾット', 'リゾット', 'a creamy risotto', 'risotto'],
  ['fd_lasagna', 'ラザニア', 'ラザニア', 'a baked lasagna', 'lasagna'], ['fd_paella', 'パエリア', 'パエリア', 'a pan of seafood paella', 'paella'],
  ['fd_fishchips', 'フィッシュアンドチップス', 'フィッシュアンドチップス', 'fish and chips', 'fish and chips'], ['fd_charcuterie', 'チーズと生ハムの盛り合わせ', 'チーズと生ハムの盛り合わせ', 'a cheese and charcuterie board', 'charcuterie board'],
  # 中華
  ['fd_mapo', '麻婆豆腐', '麻婆豆腐', 'mapo tofu', 'mapo tofu'], ['fd_chahan', 'チャーハン', 'チャーハン', 'fried rice', 'fried rice'],
  ['fd_xlb', '小籠包', 'せいろの小籠包', 'soup dumplings in a bamboo steamer', 'xiaolongbao'], ['fd_dimsum', '点心', '点心の盛り合わせ', 'an assortment of dim sum', 'dim sum'],
  ['fd_subuta', '酢豚', '酢豚', 'sweet and sour pork', 'sweet and sour pork'], ['fd_ebichili', 'エビチリ', 'エビチリ', 'chili shrimp', 'chili shrimp'],
  ['fd_harumaki', '春巻き', '春巻き', 'crispy spring rolls', 'spring rolls'], ['fd_tantan', '担々麺', '担々麺', 'dandan noodles', 'dandan noodles'],
  ['fd_hiyachu', '冷やし中華', '冷やし中華', 'hiyashi chuka, chilled noodle salad', 'hiyashi chuka'], ['fd_peking', '北京ダック', '北京ダック', 'Peking duck', 'peking duck'],
  # アジア・世界
  ['fd_bibim', 'ビビンバ', '石焼きビビンバ', 'stone-pot bibimbap', 'bibimbap'], ['fd_jjigae', 'チゲ', 'キムチチゲ', 'kimchi jjigae stew', 'kimchi jjigae'],
  ['fd_samgyeop', 'サムギョプサル', 'サムギョプサル', 'Korean samgyeopsal pork belly barbecue', 'samgyeopsal'], ['fd_pho', 'フォー', 'フォー', 'a bowl of Vietnamese pho', 'pho'],
  ['fd_banhmi', 'バインミー', 'バインミー', 'a banh mi sandwich', 'banh mi'], ['fd_namaharu', '生春巻き', '生春巻き', 'fresh rice-paper spring rolls', 'fresh spring rolls'],
  ['fd_gapao', 'ガパオライス', 'ガパオライス', 'Thai basil chicken over rice with a fried egg', 'gapao rice'], ['fd_padthai', 'パッタイ', 'パッタイ', 'pad thai', 'pad thai'],
  ['fd_tomyum', 'トムヤムクン', 'トムヤムクン', 'tom yum soup', 'tom yum'], ['fd_naan', 'インドカレーとナン', 'インドカレーとナン', 'Indian curry with naan', 'indian curry, naan'],
  ['fd_biryani', 'ビリヤニ', 'ビリヤニ', 'biryani', 'biryani'], ['fd_kebab', 'ケバブ', 'ケバブ', 'kebabs', 'kebab'],
  ['fd_hummus', 'フムスと野菜', 'フムスと野菜', 'hummus with vegetables', 'hummus'], ['fd_taco', 'タコス', 'タコス', 'tacos', 'tacos'],
  ['fd_burrito', 'ブリトー', 'ブリトー', 'a burrito', 'burrito'], ['fd_locomoco', 'ロコモコ', 'ロコモコ', 'loco moco', 'loco moco'],
  ['fd_poke', 'ポキ丼', 'ポキ丼', 'a poke bowl', 'poke bowl'], ['fd_borscht', 'ボルシチ', 'ボルシチ', 'borscht', 'borscht'],
  # パン・朝ごはん
  ['fd_croissant', 'クロワッサン', 'クロワッサン', 'flaky croissants', 'croissant'], ['fd_bagel', 'ベーグル', 'ベーグル', 'bagels', 'bagel'],
  ['fd_toast', 'トースト', 'バターをのせたトースト', 'buttered toast', 'toast'], ['fd_ftoast', 'フレンチトースト', 'フレンチトースト', 'French toast', 'french toast'],
  ['fd_waffle', 'ワッフル', 'ワッフル', 'waffles', 'waffles'], ['fd_eggsben', 'エッグベネディクト', 'エッグベネディクト', 'eggs Benedict', 'eggs benedict'],
  ['fd_granola', 'グラノーラとヨーグルト', 'グラノーラとヨーグルト', 'granola with yogurt and fruit', 'granola bowl'], ['fd_acai', 'アサイーボウル', 'アサイーボウル', 'an açaí bowl', 'acai bowl'],
  # ケーキ・洋菓子
  ['fd_shortcake', 'いちごのショートケーキ', 'いちごのショートケーキ', 'a strawberry shortcake', 'strawberry shortcake'], ['fd_cheesecake', 'チーズケーキ', 'チーズケーキ', 'a cheesecake', 'cheesecake'],
  ['fd_montblanc', 'モンブラン', 'モンブラン', 'a Mont Blanc chestnut cake', 'mont blanc'], ['fd_tart', 'フルーツタルト', 'フルーツタルト', 'a fruit tart', 'fruit tart'],
  ['fd_choux', 'シュークリーム', 'シュークリーム', 'cream puffs', 'cream puff'], ['fd_tiramisu', 'ティラミス', 'ティラミス', 'tiramisu', 'tiramisu'],
  ['fd_pudding', 'プリン', 'カラメルのプリン', 'a caramel custard pudding', 'custard pudding'], ['fd_macaron', 'マカロン', 'マカロン', 'colorful macarons', 'macarons'],
  ['fd_cookie', 'クッキー', 'クッキー', 'cookies', 'cookies'], ['fd_cupcake', 'カップケーキ', 'カップケーキ', 'cupcakes', 'cupcakes'],
  ['fd_afternoon', 'アフタヌーンティーのスタンド', 'アフタヌーンティーの3段のスタンド', 'a three-tier afternoon tea stand', 'afternoon tea stand'], ['fd_weddingcake', 'ウェディングケーキ', 'ウェディングケーキ', 'a tiered wedding cake', 'wedding cake'],
  # 和菓子
  ['fd_dorayaki', 'どら焼き', 'どら焼き', 'dorayaki pancakes', 'dorayaki'], ['fd_daifuku', '大福', 'いちご大福', 'strawberry daifuku', 'daifuku'],
  ['fd_yokan', '羊羹', '羊羹', 'yokan sweet bean jelly', 'yokan'], ['fd_nerikiri', '練り切り', '季節の練り切り', 'seasonal nerikiri sweets', 'nerikiri'],
  ['fd_kashiwa', '柏餅', '柏餅', 'kashiwa mochi', 'kashiwa mochi'], ['fd_ohagi', 'おはぎ', 'おはぎ', 'ohagi rice cakes', 'ohagi'], ['fd_warabi', 'わらび餅', 'わらび餅', 'warabi mochi', 'warabi mochi'],
  # 果物・食材
  ['fd_strawberry', 'いちご', 'つやのあるいちご', 'glossy strawberries', 'strawberries'], ['fd_watermelon', 'スイカ', '切ったスイカ', 'slices of watermelon', 'watermelon'],
  ['fd_veg', '新鮮な野菜', '新鮮な野菜', 'fresh vegetables', 'fresh vegetables'], ['fd_seafood', '新鮮な魚介', '新鮮な魚介', 'fresh seafood', 'fresh seafood'],
  ['fd_rice', '炊きたてのごはん', '炊きたてのごはん', 'freshly cooked rice', 'steamed rice'], ['fd_spice', 'スパイス', '色とりどりのスパイス', 'colorful spices', 'spices'],
  # 飲み物
  ['fd_latte', 'ラテアート', 'ラテアートのカフェラテ', 'a cafe latte with latte art', 'latte art'], ['fd_icecoffee', 'アイスコーヒー', 'アイスコーヒー', 'an iced coffee', 'iced coffee'],
  ['fd_blacktea', '紅茶', 'ティーカップの紅茶', 'a cup of black tea', 'black tea'], ['fd_matchalatte', '抹茶ラテ', '抹茶ラテ', 'a matcha latte', 'matcha latte'],
  ['fd_bubbletea', 'タピオカミルクティー', 'タピオカミルクティー', 'a bubble milk tea', 'bubble tea'], ['fd_creamsoda', 'クリームソーダ', 'クリームソーダ', 'a cream soda float', 'cream soda'],
  ['fd_lemonade', 'レモネード', 'レモネード', 'a glass of lemonade', 'lemonade'], ['fd_hotchoco', 'ホットチョコレート', 'ホットチョコレート', 'a mug of hot chocolate', 'hot chocolate'],
  ['fd_shake', 'ミルクシェイク', 'ミルクシェイク', 'a milkshake', 'milkshake'], ['fd_sodawater', '炭酸水', '氷とレモンの炭酸水', 'sparkling water with ice and lemon', 'sparkling water'],
  # お酒
  ['fd_beer', 'ビール', 'ジョッキのビール', 'a mug of draft beer', 'draft beer'], ['fd_highball', 'ハイボール', 'ハイボール', 'a highball', 'highball'],
  ['fd_whisky', 'ウイスキー', 'ロックのウイスキー', 'whisky on the rocks', 'whisky'], ['fd_champagne', 'シャンパン', 'シャンパン', 'a glass of champagne', 'champagne'],
  ['fd_sour', 'レモンサワー', 'レモンサワー', 'a lemon sour', 'lemon sour'], ['fd_mocktail', 'ノンアルコールのカクテル', 'ノンアルコールのカクテル', 'a non-alcoholic mocktail', 'mocktail']])
_order('fdish', [('和食', ['fd_teishoku', 'fd_sushi', 'fd_temaki', 'fd_sashimi', 'fd_chirashi', 'fd_inari', 'fd_kaiseki', 'fd_tempura', 'fd_fish', 'fd_tamago', 'fd_miso', 'fd_chawan', 'fd_nikujaga', 'fd_onigiri', 'fd_bento', 'fd_osechi']),
  ('丼・麺・鍋', ['fd_kaisendon', 'fd_gyudon', 'fd_oyako', 'fd_tendon', 'fd_unaju', 'fd_ramen', 'fd_tsukemen', 'fd_soba', 'fd_udon', 'fd_somen', 'fd_yakisoba', 'fd_nabe', 'fd_sukiyaki', 'fd_shabu', 'fd_oden', 'fd_chazuke']),
  ('家庭の味・軽食', ['fd_curry', 'fd_takoyaki', 'fd_okono', 'fd_monja', 'fd_yakitori', 'fd_yakiniku', 'fd_gyoza', 'fd_karaage', 'fd_korokke', 'fd_ebifry', 'fd_omurice', 'fd_hamburg', 'fd_tonkatsu', 'fd_napo', 'fd_doria', 'fd_gratin', 'fd_stew', 'fd_rollcab']),
  ('洋食', ['fd_pasta', 'fd_pizza', 'fd_burger', 'fd_hotdog', 'fd_fries', 'fd_sand', 'fd_steak', 'fd_roastbeef', 'fd_roastchicken', 'fd_bbq', 'fd_risotto', 'fd_lasagna', 'fd_paella', 'fd_fishchips', 'fd_charcuterie', 'fd_omelet', 'fd_salad', 'fd_soup']),
  ('中華', ['fd_mapo', 'fd_chahan', 'fd_xlb', 'fd_dimsum', 'fd_subuta', 'fd_ebichili', 'fd_harumaki', 'fd_tantan', 'fd_hiyachu', 'fd_peking']),
  ('アジア・世界の料理', ['fd_bibim', 'fd_jjigae', 'fd_samgyeop', 'fd_pho', 'fd_banhmi', 'fd_namaharu', 'fd_gapao', 'fd_padthai', 'fd_tomyum', 'fd_naan', 'fd_biryani', 'fd_kebab', 'fd_hummus', 'fd_taco', 'fd_burrito', 'fd_locomoco', 'fd_poke', 'fd_borscht']),
  ('パン・朝ごはん', ['fd_bread', 'fd_croissant', 'fd_bagel', 'fd_toast', 'fd_ftoast', 'fd_breakfast', 'fd_eggsben', 'fd_pancake', 'fd_waffle', 'fd_granola', 'fd_acai']),
  ('ケーキ・洋菓子', ['fd_cake', 'fd_shortcake', 'fd_cheesecake', 'fd_montblanc', 'fd_tart', 'fd_bdaycake', 'fd_xmascake', 'fd_weddingcake', 'fd_choux', 'fd_tiramisu', 'fd_pudding', 'fd_macaron', 'fd_cookie', 'fd_cupcake', 'fd_donut', 'fd_crepe', 'fd_parfait', 'fd_afternoon', 'fd_ice', 'fd_kakigori', 'fd_choco']),
  ('和菓子', ['fd_wagashi', 'fd_nerikiri', 'fd_dango', 'fd_taiyaki', 'fd_dorayaki', 'fd_daifuku', 'fd_yokan', 'fd_kashiwa', 'fd_ohagi', 'fd_warabi']),
  ('果物・食材', ['fd_fruit', 'fd_strawberry', 'fd_watermelon', 'fd_veg', 'fd_seafood', 'fd_rice', 'fd_spice']),
  ('飲み物', ['fd_coffee', 'fd_latte', 'fd_icecoffee', 'fd_tea', 'fd_blacktea', 'fd_matcha', 'fd_matchalatte', 'fd_bubbletea', 'fd_juice', 'fd_smoothie', 'fd_lemonade', 'fd_creamsoda', 'fd_hotchoco', 'fd_shake', 'fd_sodawater']),
  ('お酒', ['fd_beer', 'fd_highball', 'fd_sour', 'fd_whisky', 'fd_wine', 'fd_champagne', 'fd_cocktail', 'fd_sake', 'fd_mocktail'])])
_ext('fplate', [['fp_ichiju', '一汁三菜', '一汁三菜の和の献立', 'a traditional Japanese set of one soup and three dishes', 'ichiju sansai'],
  ['fp_one', 'ワンプレート', 'ひと皿にまとめたワンプレート', 'a one-plate meal', 'one plate meal'], ['fp_buffet', 'ビュッフェ', 'ビュッフェのように並べる', 'a buffet spread', 'buffet spread'],
  ['fp_family', '大皿でみんなで', '大皿に盛ってみんなで取り分ける', 'family-style platters to share', 'family style'], ['fp_street', '屋台風', '屋台のように手軽に', 'casual street-food style', 'street food style'],
  ['fp_tall', '高さを出す', '高さを出して立体的に盛る', 'tall, layered plating', 'tall plating']])
_ext('fware', [['fw_donabe', '土鍋', '土鍋', 'a clay donabe pot', 'donabe'], ['fw_seiro', 'せいろ', '竹のせいろ', 'a bamboo steamer', 'bamboo steamer'],
  ['fw_wappa', '曲げわっぱ', '曲げわっぱの弁当箱', 'a bentwood magewappa box', 'magewappa'], ['fw_enamel', 'ホーロー', 'ホーローの器', 'enamelware', 'enamelware'],
  ['fw_black', '黒い皿', '黒い皿', 'a matte black plate', 'black plate'], ['fw_pastel', 'パステルの皿', 'パステル色の皿', 'pastel-colored plates', 'pastel plates'],
  ['fw_porcelain', '白磁', '白磁の器', 'white porcelain ware', 'white porcelain'], ['fw_teapot', 'ティーポット', 'ティーポットとカップ', 'a teapot and cups', 'teapot'],
  ['fw_jar', 'ガラスのびん', 'ガラスのびん', 'a glass jar', 'glass jar'], ['fw_takeout', 'テイクアウトのカップ', 'テイクアウトのカップ', 'a takeaway cup', 'takeaway cup']])
_ext('fstate', [['fs_slice', '切り分けた', '切り分けたところ', 'freshly sliced', 'sliced'], ['fs_drip', 'とろりと垂れる', 'とろりと垂れている', 'dripping slowly', 'dripping'],
  ['fs_foam', '泡', 'きめ細かい泡', 'fine, creamy foam', 'foam'], ['fs_grill', '焼き目', 'こんがりした焼き目', 'golden grill marks', 'grill marks'],
  ['fs_fluffy', 'ふわふわ', 'ふわふわの食感', 'soft and fluffy', 'fluffy'], ['fs_sugar', '粉砂糖', '粉砂糖をふったところ', 'dusted with powdered sugar', 'powdered sugar'],
  ['fs_cheese', 'チーズがのびる', 'チーズがのびているところ', 'with stretchy melted cheese', 'cheese pull'], ['fs_splash', 'しぶき', '飲み物がはねるしぶき', 'a frozen splash of liquid', 'liquid splash'],
  ['fs_crisp', 'さくさく', 'さくさくの衣', 'a crisp, crunchy coating', 'crispy'], ['fs_ice', '氷', 'たっぷりの氷', 'plenty of ice', 'ice cubes']])
_ext('fprops', [['fo_tools', '調理道具', '調理道具をそばに置く', 'cooking utensils nearby', 'cooking utensils'], ['fo_napkin', 'ナプキン', '布のナプキン', 'a cloth napkin', 'cloth napkin'],
  ['fo_dark', '暗い背景', '暗い背景で浮かび上がらせる', 'a dark, moody backdrop', 'dark backdrop'], ['fo_picnic', 'ピクニック', 'ピクニックのシート', 'a picnic blanket', 'picnic blanket'],
  ['fo_washi', '和紙のマット', '和紙のランチョンマット', 'a washi paper place mat', 'washi place mat'], ['fo_board', 'メニューの黒板', '手書きのメニューの黒板', 'a handwritten chalkboard menu', 'chalkboard menu'],
  ['fo_counter', 'お店のカウンター', 'お店のカウンター', 'a restaurant counter', 'restaurant counter'], ['fo_bar', 'バーのカウンター', 'バーのカウンター', 'a bar counter', 'bar counter']])

_ext('veh', [
  ['vh_minivan', 'ミニバン', 'ミニバン', 'minivan', 'minivan'], ['vh_compact', 'コンパクトカー', 'コンパクトカー', 'compact car', 'compact car'],
  ['vh_convert', 'オープンカー', 'オープンカー', 'convertible', 'convertible'], ['vh_classic', 'クラシックカー', 'クラシックカー', 'classic car', 'classic car'],
  ['vh_ev', '電気自動車', '電気自動車', 'electric car', 'electric car'], ['vh_lux', '高級セダン', '高級セダン', 'luxury sedan', 'luxury sedan'],
  ['vh_racecar', 'レーシングカー', 'レーシングカー', 'race car', 'race car'], ['vh_rally', 'ラリーカー', 'ラリーカー', 'rally car', 'rally car'],
  ['vh_offroad', 'オフロード車', 'オフロード車', 'off-road vehicle', 'off-road vehicle'], ['vh_limo', 'リムジン', 'リムジン', 'limousine', 'limousine'],
  ['vh_van', 'バン', 'バン', 'van', 'van'], ['vh_shuttle', '自動運転のシャトル', '自動運転のシャトルバス', 'self-driving shuttle bus', 'autonomous shuttle'],
  ['vh_deliv', '宅配のバン', '宅配のバン', 'delivery van', 'delivery van'], ['vh_garbage', 'ごみ収集車', 'ごみ収集車', 'garbage truck', 'garbage truck'],
  ['vh_crane', 'クレーン車', 'クレーン車', 'mobile crane', 'mobile crane'], ['vh_dump', 'ダンプカー', 'ダンプカー', 'dump truck', 'dump truck'],
  ['vh_mixer', 'ミキサー車', 'ミキサー車', 'concrete mixer truck', 'concrete mixer truck'], ['vh_dozer', 'ブルドーザー', 'ブルドーザー', 'bulldozer', 'bulldozer'],
  ['vh_roller', 'ロードローラー', 'ロードローラー', 'road roller', 'road roller'], ['vh_snowplow', '除雪車', '除雪車', 'snowplow', 'snowplow'],
  ['vh_tanker', 'タンクローリー', 'タンクローリー', 'tanker truck', 'tanker truck'], ['vh_tow', 'レッカー車', 'レッカー車', 'tow truck', 'tow truck'],
  ['vh_combine', 'コンバイン', 'コンバイン', 'combine harvester', 'combine harvester'], ['vh_ricepl', '田植え機', '田植え機', 'rice planting machine', 'rice planter'],
  ['vh_ltd', '特急列車', '特急列車', 'limited express train', 'express train'], ['vh_subway', '地下鉄', '地下鉄', 'subway train', 'subway train'],
  ['vh_freight', '貨物列車', '貨物列車', 'freight train', 'freight train'], ['vh_maglev', 'リニアモーターカー', 'リニアモーターカー', 'maglev train', 'maglev train'],
  ['vh_cable', 'ケーブルカー', 'ケーブルカー', 'funicular railway car', 'cable car'], ['vh_local', 'ローカル線の1両の電車', 'ローカル線の1両の電車', 'single-car local train', 'local train'],
  ['vh_sightsee', '観光列車', '観光列車', 'scenic sightseeing train', 'sightseeing train'], ['vh_bizjet', 'ビジネスジェット', 'ビジネスジェット', 'business jet', 'business jet'],
  ['vh_glider', 'グライダー', 'グライダー', 'glider', 'glider'], ['vh_airship', '飛行船', '飛行船', 'airship', 'airship'],
  ['vh_seaplane', '水上飛行機', '水上飛行機', 'seaplane', 'seaplane'], ['vh_evtol', '空飛ぶクルマ', '空飛ぶクルマ（電動の小型機）', 'electric flying taxi (eVTOL)', 'evtol air taxi'],
  ['vh_para', 'パラグライダー', 'パラグライダー', 'paraglider', 'paraglider'], ['vh_ferry', 'フェリー', 'フェリー', 'car ferry', 'ferry'],
  ['vh_fastboat', '高速船', '高速船', 'high-speed passenger boat', 'high speed boat'], ['vh_tall', '帆船', '大きな帆船', 'tall sailing ship', 'tall ship'],
  ['vh_rowboat', '手こぎボート', '手こぎボート', 'rowboat', 'rowboat'], ['vh_jetski', '水上バイク', '水上バイク', 'jet ski', 'jet ski'],
  ['vh_tourboat', '遊覧船', '遊覧船', 'sightseeing boat', 'tour boat'], ['vh_cargo', '貨物船', 'コンテナを積んだ貨物船', 'container ship', 'container ship'],
  ['vh_tug', 'タグボート', 'タグボート', 'tugboat', 'tugboat'], ['vh_gondola', 'ゴンドラ（水の都）', '運河のゴンドラ', 'canal gondola', 'gondola'],
  ['vh_bigbike', '大型バイク', '大型バイク', 'touring motorcycle', 'touring motorcycle'], ['vh_mx', 'オフロードバイク', 'オフロードバイク', 'dirt bike', 'dirt bike'],
  ['vh_mama', 'ママチャリ', 'かご付きの自転車', 'city bicycle with a front basket', 'city bicycle'], ['vh_ebike', '電動アシスト自転車', '電動アシスト自転車', 'electric-assist bicycle', 'e-bike'],
  ['vh_bmx', 'BMX', 'BMX', 'BMX bike', 'bmx'], ['vh_tandem', 'タンデム自転車', '2人乗りのタンデム自転車', 'tandem bicycle', 'tandem bicycle'],
  ['vh_wheelchair', '車いす', '車いす', 'wheelchair', 'wheelchair'], ['vh_tuktuk', 'トゥクトゥク', 'トゥクトゥク', 'tuk-tuk', 'tuk tuk'],
  ['vh_dogsled', '犬ぞり', '犬ぞり', 'dog sled', 'dog sled'], ['vh_snowmobile', 'スノーモービル', 'スノーモービル', 'snowmobile', 'snowmobile'],
  ['vh_golfcart', 'ゴルフカート', 'ゴルフカート', 'golf cart', 'golf cart'], ['vh_rover', '月面車', '月面車', 'lunar rover', 'lunar rover']])
_order('veh', [('車', ['vh_sedan', 'vh_compact', 'vh_kei', 'vh_minivan', 'vh_wagon', 'vh_suv', 'vh_offroad', 'vh_sports', 'vh_convert', 'vh_lux', 'vh_limo', 'vh_classic', 'vh_ev', 'vh_racecar', 'vh_rally', 'vh_camper', 'vh_pickup', 'vh_van', 'vh_taxi', 'vh_shuttle']),
  ('働く車', ['vh_food', 'vh_deliv', 'vh_truck', 'vh_bus', 'vh_coach', 'vh_fire', 'vh_amb', 'vh_garbage', 'vh_tow', 'vh_tanker', 'vh_snowplow', 'vh_exc', 'vh_crane', 'vh_dump', 'vh_mixer', 'vh_dozer', 'vh_roller', 'vh_fork', 'vh_tractor', 'vh_combine', 'vh_ricepl', 'vh_golfcart']),
  ('鉄道', ['vh_train', 'vh_subway', 'vh_ltd', 'vh_hsr', 'vh_maglev', 'vh_local', 'vh_sightsee', 'vh_sleeper', 'vh_freight', 'vh_tram', 'vh_mono', 'vh_cable', 'vh_trolley', 'vh_steam', 'vh_rope']),
  ('空', ['vh_plane', 'vh_bizjet', 'vh_prop', 'vh_seaplane', 'vh_glider', 'vh_heli', 'vh_evtol', 'vh_drone', 'vh_balloon', 'vh_airship', 'vh_para']),
  ('海・川', ['vh_cruise', 'vh_ferry', 'vh_fastboat', 'vh_tourboat', 'vh_cargo', 'vh_tug', 'vh_fboat', 'vh_tall', 'vh_yacht', 'vh_yakata', 'vh_gondola', 'vh_rowboat', 'vh_canoe', 'vh_jetski', 'vh_sub']),
  ('二輪・小さな乗り物', ['vh_bike', 'vh_mama', 'vh_ebike', 'vh_road', 'vh_bmx', 'vh_tandem', 'vh_moto', 'vh_bigbike', 'vh_mx', 'vh_scoot', 'vh_kick', 'vh_wheelchair']),
  ('旅・そのほか', ['vh_rick', 'vh_carriage', 'vh_tuktuk', 'vh_dogsled', 'vh_snowmobile']),
  ('宇宙・空想', ['vh_rocket', 'vh_rover', 'vh_ship'])])
_ext('vcol', [['vc_pk', 'ピンク', 'ピンクの', 'pink', 'pink'], ['vc_pp', '紫', '紫の', 'purple', 'purple'], ['vc_gold', '金', '金色の', 'gold', 'gold'],
  ['vc_two', 'ツートン', '2色に塗り分けた', 'two-tone', 'two-tone paint'], ['vc_wood', '木目', '木目の', 'wood-grain', 'wood grain'], ['vc_mint', 'ミント', 'ミントグリーンの', 'mint green', 'mint green']])
_ext('vstate', [['vs_wash', '洗車中', '泡で洗車しているところ', 'being washed with soap suds', 'car wash foam'], ['vs_dust', 'ほこり', 'ほこりをかぶった', 'covered in dust', 'dusty'],
  ['vs_wrap', 'ラッピング', '広告の柄でラッピングした', 'with a printed advertising wrap', 'vehicle wrap'], ['vs_decor', '飾りつけ', '花とリボンで飾りつけた', 'decorated with flowers and ribbons', 'decorated'],
  ['vs_charge', '充電中', '充電ケーブルをつないで充電している', 'plugged in and charging', 'charging'], ['vs_cargo', '荷台がいっぱい', '荷台にたくさんの荷物を積んだ', 'with a fully loaded cargo bed', 'loaded cargo']])
_ext('vhmove', [['vm_drift', 'ドリフト', 'タイヤの煙を上げてドリフトしている', 'drifting with tire smoke', 'drifting'], ['vm_jam', '渋滞', '渋滞の列に並んでいる', 'stuck in a traffic jam', 'traffic jam'],
  ['vm_bridge', '橋を渡る', '橋を渡っている', 'crossing a bridge', 'crossing bridge'], ['vm_tunnel', 'トンネルを抜ける', 'トンネルを抜けるところ', 'emerging from a tunnel', 'exiting tunnel'],
  ['vm_snowroad', '雪道を走る', '雪道を走っている', 'driving along a snowy road', 'snowy road'], ['vm_flying', '空を飛ぶ', '空を飛んでいる', 'flying through the sky', 'flying'],
  ['vm_depart', '出港する', '港を出ていくところ', 'leaving the harbor', 'departing harbor'], ['vm_unload', '荷物の積みおろし', '荷物を積みおろししている', 'being loaded or unloaded', 'loading cargo'],
  ['vm_line', '列になって進む', '何台も列になって進んでいる', 'moving in a convoy', 'convoy']])
_ext('vview', [['vw_aerial', '空から', '空から見下ろす', 'seen from high above', 'aerial view'], ['vw_detail', '部分のアップ', 'ライトやホイールなど部分のアップ', 'a close-up of a detail such as the headlight or wheel', 'detail close-up'],
  ['vw_lineup', 'ずらりと並べる', '何台もずらりと並べる', 'several lined up in a row', 'lineup'], ['vw_cabin', '車内（客席）', '客席から車内を見る', 'the cabin interior seen from the passenger seats', 'interior cabin']])

# ---- 人物：職業・髪・表情・ポーズ・服・関係・小物 ----
_ext('job', [
  ['jb_sales', '営業', '営業のスーツと名刺入れ', 'a sales professional’s suit with a business card case', 'sales professional, suit'], ['jb_ceo', '経営者', '上質なスーツの経営者', 'an executive in a well-tailored suit', 'executive'],
  ['jb_hr', '人事', 'きちんとしたオフィスカジュアルと社員証', 'neat office attire with an ID badge', 'hr staff'], ['jb_call', 'コールセンター', 'ヘッドセットをつけたオフィスカジュアル', 'office attire with a headset', 'call center operator'],
  ['jb_data', 'データサイエンティスト', 'シンプルなニットと社員証', 'a simple knit top with an ID badge', 'data scientist'], ['jb_bank', '銀行の窓口', '銀行の窓口の制服', 'a bank teller uniform', 'bank teller'],
  ['jb_realtor', '不動産の営業', 'スーツと物件の資料', 'a suit with property brochures', 'real estate agent'], ['jb_architect', '建築家', 'シャツと図面', 'a shirt with blueprints', 'architect'],
  ['jb_interior', 'インテリアコーディネーター', 'きれいめの服と色見本', 'smart clothes with color swatches', 'interior designer'], ['jb_interp', '通訳', 'スーツとイヤホン', 'a suit with an interpreting earpiece', 'interpreter'],
  ['jb_concierge', 'コンシェルジュ', 'コンシェルジュの制服', 'a concierge uniform', 'concierge'], ['jb_ground', '空港のグランドスタッフ', '空港のグランドスタッフの制服', 'an airport ground staff uniform', 'airport ground staff'],
  ['jb_atc', '航空管制官', 'ヘッドセットをつけた管制官', 'an air traffic controller with a headset', 'air traffic controller'], ['jb_weather', '気象予報士', 'ジャケットと天気図', 'a jacket with a weather map', 'weather forecaster'],
  ['jb_curator', '学芸員', '白い手袋の学芸員', 'a museum curator with white gloves', 'museum curator'], ['jb_editor', '編集者', 'カーディガンと校正紙', 'a cardigan with proof sheets', 'editor'],
  ['jb_manga', '漫画家', '作業着とペンタブレット', 'casual work clothes with a pen tablet', 'manga artist'], ['jb_illust', 'イラストレーター', 'エプロンと絵の道具', 'an apron with art supplies', 'illustrator'],
  ['jb_videog', '映像カメラマン', '撮影機材を持つカメラマン', 'a videographer with filming gear', 'videographer'], ['jb_creator', '動画クリエイター', 'マイクとカメラの前のカジュアルな服', 'casual clothes in front of a mic and camera', 'video creator'],
  ['jb_mc', '司会', '司会のスーツとマイク', 'an emcee’s suit with a microphone', 'emcee'], ['jb_wedplan', 'ブライダルプランナー', 'きちんとしたスーツと資料', 'a neat suit with planning folders', 'wedding planner'],
  ['jb_nakai', '旅館の仲居', '仲居の着物', 'a ryokan attendant’s kimono uniform', 'ryokan attendant'], ['jb_manager', '店長', '店のエプロンと名札', 'a store apron and name tag', 'store manager'],
  ['jb_patissier', 'パティシエ', '白いコックコートのパティシエ', 'a pastry chef in a white chef’s jacket', 'pastry chef'], ['jb_wagashi', '和菓子職人', '和菓子職人の白衣', 'a wagashi confectioner’s white coat', 'wagashi artisan'],
  ['jb_itamae', '板前', '板前の白衣と和帽子', 'an itamae’s white coat and cap', 'itamae chef'], ['jb_toji', '酒造りの職人', '酒蔵の作業着', 'sake brewery work clothes', 'sake brewer'],
  ['jb_tea', '茶道の先生', '着物の茶道の先生', 'a tea ceremony teacher in a kimono', 'tea ceremony teacher'], ['jb_kitsuke', '着付け師', '着物の着付け師', 'a kimono dresser in a kimono', 'kimono dresser'],
  ['jb_shodo', '書道家', '作務衣の書道家', 'a calligrapher in samue work wear', 'calligrapher'], ['jb_smith', '鍛冶職人', '鍛冶の前掛け', 'a blacksmith’s apron', 'blacksmith'],
  ['jb_watch', '時計職人', 'ルーペをつけた時計職人', 'a watchmaker with a loupe', 'watchmaker'], ['jb_perfumer', '調香師', '白衣の調香師', 'a perfumer in a lab coat', 'perfumer'],
  ['jb_hanabi', '花火師', '法被の花火師', 'a fireworks artisan in a happi coat', 'fireworks maker'], ['jb_bee', '養蜂家', '養蜂の防護服', 'a beekeeping suit', 'beekeeper'],
  ['jb_dairy', '酪農家', '酪農の作業着と長靴', 'dairy farm work clothes and boots', 'dairy farmer'], ['jb_forest', '林業', '林業の作業着とヘルメット', 'forestry work clothes with a helmet', 'forestry worker'],
  ['jb_elec', '電気工事士', '電気工事の作業着と工具ベルト', 'electrician work clothes with a tool belt', 'electrician'], ['jb_weld', '溶接工', '溶接の面と作業着', 'a welding mask and work clothes', 'welder'],
  ['jb_mover', '引っ越しスタッフ', '引っ越しスタッフの作業着', 'a moving company uniform', 'mover'], ['jb_post', '郵便配達員', '郵便配達の制服', 'a mail carrier uniform', 'mail carrier'],
  ['jb_fooddeliv', 'フードデリバリー', '保温バッグを背負った配達員', 'a delivery rider with an insulated backpack', 'food delivery rider'], ['jb_guard', '警備員', '警備員の制服', 'a security guard uniform', 'security guard'],
  ['jb_paramedic', '救急隊員', '救急隊員の制服', 'a paramedic uniform', 'paramedic'], ['jb_pt', '理学療法士', 'リハビリのスタッフのウェア', 'physical therapist scrubs', 'physical therapist'],
  ['jb_dh', '歯科衛生士', '歯科衛生士の制服', 'a dental hygienist uniform', 'dental hygienist'], ['jb_nailist', 'ネイリスト', 'ネイリストのエプロン', 'a nail artist’s apron', 'nail artist'],
  ['jb_esthe', 'エステティシャン', 'エステティシャンの制服', 'an esthetician uniform', 'esthetician'], ['jb_mua', 'メイクアップアーティスト', 'メイク道具を持つ黒い服', 'black clothing with makeup brushes', 'makeup artist'],
  ['jb_stylist', 'スタイリスト', 'おしゃれな服と服のラック', 'stylish clothes beside a garment rack', 'fashion stylist'], ['jb_model', 'ファッションモデル', 'シンプルな服のモデル', 'a fashion model in simple clothing', 'fashion model'],
  ['jb_singer', '歌手', 'ステージの衣装とマイク', 'a stage outfit with a microphone', 'singer'], ['jb_dj', 'DJ', 'ヘッドホンをつけた DJ', 'a DJ with headphones', 'dj'],
  ['jb_dancer', 'ダンサー', 'ダンサーの衣装', 'a dancer’s outfit', 'dancer'], ['jb_va', '声優', 'マイクの前のカジュアルな服', 'casual clothes in front of a studio mic', 'voice actor'],
  ['jb_yoga', 'ヨガの先生', 'ヨガウェア', 'yoga wear', 'yoga instructor'], ['jb_mguide', '登山ガイド', '登山の服装と装備', 'mountain guide gear', 'mountain guide'],
  ['jb_diver', 'ダイビングのインストラクター', 'ウェットスーツとダイビングの装備', 'a wetsuit and scuba gear', 'dive instructor'], ['jb_lifeguard', 'ライフセーバー', 'ライフセーバーの服と救助用のブイ', 'lifeguard clothing with a rescue buoy', 'lifeguard'],
  ['jb_keeper', '動物園の飼育員', '飼育員の作業着', 'a zookeeper uniform', 'zookeeper'], ['jb_groomer', 'トリマー', 'トリマーのエプロン', 'a pet groomer’s apron', 'pet groomer']])
_order('job', [('オフィス・営業', ['jb_sales', 'jb_ceo', 'jb_hr', 'jb_call', 'jb_eng', 'jb_data', 'jb_designer', 'jb_bank', 'jb_realtor', 'jb_architect', 'jb_interior', 'jb_interp', 'jb_recept', 'jb_editor', 'jb_reporter', 'jb_announcer', 'jb_weather']),
  ('医療・介護', ['jb_doctor', 'jb_nurse', 'jb_care', 'jb_pharm', 'jb_dentist', 'jb_dh', 'jb_pt', 'jb_paramedic', 'jb_vet']),
  ('接客・サービス', ['jb_shop', 'jb_manager', 'jb_hotel', 'jb_concierge', 'jb_nakai', 'jb_ca', 'jb_ground', 'jb_guide', 'jb_wedplan', 'jb_mc', 'jb_hair', 'jb_nailist', 'jb_esthe', 'jb_mua', 'jb_stylist', 'jb_clean', 'jb_guard']),
  ('飲食', ['jb_chef', 'jb_itamae', 'jb_sushi', 'jb_ramen', 'jb_patissier', 'jb_baker', 'jb_wagashi', 'jb_barista', 'jb_bar', 'jb_somm', 'jb_toji']),
  ('ものづくり・現場', ['jb_factory', 'jb_build', 'jb_carp', 'jb_elec', 'jb_weld', 'jb_mech', 'jb_lab', 'jb_perfumer', 'jb_smith', 'jb_watch', 'jb_potter', 'jb_tailor', 'jb_hanabi']),
  ('物流・交通', ['jb_ware', 'jb_deliv', 'jb_fooddeliv', 'jb_post', 'jb_mover', 'jb_driver', 'jb_station', 'jb_pilot', 'jb_atc', 'jb_captain', 'jb_fire', 'jb_astro']),
  ('農林水産・自然', ['jb_farm', 'jb_dairy', 'jb_bee', 'jb_forest', 'jb_fish', 'jb_garden', 'jb_florist', 'jb_keeper', 'jb_groomer', 'jb_mguide', 'jb_diver', 'jb_lifeguard']),
  ('教育・文化・表現', ['jb_teacher', 'jb_lib', 'jb_curator', 'jb_tea', 'jb_kitsuke', 'jb_shodo', 'jb_writer', 'jb_manga', 'jb_illust', 'jb_painter', 'jb_photog', 'jb_videog', 'jb_creator', 'jb_model', 'jb_singer', 'jb_dj', 'jb_dancer', 'jb_va', 'jb_yoga', 'jb_trainer'])])

_ext('hstyle', [['hs_pixie', 'ピクシーカット', 'ピクシーカット', 'a pixie cut', 'pixie cut'], ['hs_handsome', 'ハンサムショート', 'ハンサムショート', 'a sleek handsome short cut', 'handsome short cut'],
  ['hs_kubire', 'くびれヘア', '首もとがくびれたレイヤー', 'a layered cut that curves in at the neck', 'kubire hair'], ['hs_tassel', 'タッセルカット', '毛先をそろえたタッセルカット', 'a blunt tassel cut', 'tassel cut'],
  ['hs_yoshin', '韓国風のゆるい巻き', '韓国風のゆるく大きな巻き髪', 'Korean-style loose voluminous waves', 'korean loose waves'], ['hs_pomp', 'ポンパドール', 'ポンパドール', 'a pompadour', 'pompadour'],
  ['hs_twist', 'ツイストパーマ', 'ツイストパーマ', 'twist-perm curls', 'twist perm'], ['hs_nami', '波巻き', '波のような波巻き', 'mermaid-like crimped waves', 'crimped waves'],
  ['hs_natcurl', 'ナチュラルな巻き毛', '生まれつきのような巻き毛', 'natural curly hair', 'natural curls'], ['hs_slick', 'ウェットなかきあげ', 'ジェルでぬれた感じにかきあげる', 'a wet-look slicked-back style', 'wet slicked back'],
  ['hs_grayshort', 'グレイヘアのショート', 'グレイヘアを生かしたショート', 'a short cut that embraces natural gray', 'gray short hair'], ['hs_buzzdesign', 'ラインを入れた刈り上げ', 'ラインを入れた刈り上げ', 'a fade with a shaved line design', 'hair design fade']])
_fo('hstyle', ['hs_kubire', 'hs_nami'])
_mo('hstyle', ['hs_pomp', 'hs_buzzdesign'])
_ext('harr', [['ha_kururin', 'くるりんぱ', 'くるりんぱのまとめ髪', 'a twisted half-up style', 'twisted half up'], ['ha_yakai', '夜会巻き', '夜会巻き', 'an elegant French twist', 'french twist'],
  ['ha_amioroshi', '編みおろし', 'ゆるい編みおろし', 'a loose braid falling over the shoulder', 'loose braid'], ['ha_sidepony', 'サイドのポニーテール', '片側に寄せたポニーテール', 'a side ponytail', 'side ponytail'],
  ['ha_topknot', '高いお団子', '頭のてっぺんのお団子', 'a high top knot', 'top knot'], ['ha_scarf', 'スカーフでまとめる', 'スカーフでまとめた髪', 'hair tied with a silk scarf', 'scarf tied hair']])
_fo('harr', ['ha_kururin', 'ha_yakai', 'ha_amioroshi', 'ha_sidepony', 'ha_scarf'])
_ext('expr', [['e_excited', 'わくわく', 'わくわくした表情', 'an excited, eager expression', 'excited'], ['e_determined', '決意', '決意のこもった表情', 'a determined expression', 'determined'],
  ['e_grateful', '感謝', '感謝の気持ちがにじむ表情', 'a grateful, heartfelt expression', 'grateful'], ['e_welcome', '歓迎の笑顔', '迎え入れるような明るい笑顔', 'a warm welcoming smile', 'welcoming smile'],
  ['e_empathy', '共感', 'うなずきながら話を聞く表情', 'an empathetic listening expression', 'empathetic'], ['e_apology', '申し訳なさそう', '申し訳なさそうな表情', 'an apologetic expression', 'apologetic'],
  ['e_delight', '大喜び', '思わず声が出るほど喜ぶ表情', 'a delighted, overjoyed expression', 'delighted'], ['e_curious', '興味しんしん', '興味しんしんの表情', 'a curious, interested expression', 'curious'],
  ['e_relax', 'くつろいだ', 'くつろいだ表情', 'a relaxed, at-ease expression', 'relaxed']])
_ext('pose', [['p_bowdeep', '深くおじぎ', '深くおじぎをしている', 'bowing deeply', 'deep bow'], ['p_guide', '手で案内する', '手のひらで行き先を案内している', 'gesturing the way with an open palm', 'guiding gesture'],
  ['p_serve', '料理を運ぶ', '料理を運んでいる', 'carrying a dish to serve', 'serving food'], ['p_whiteboard', 'ホワイトボードに書く', 'ホワイトボードに書いている', 'writing on a whiteboard', 'writing on whiteboard'],
  ['p_tabletshow', 'タブレットで説明', 'タブレットを見せながら説明している', 'explaining while showing a tablet', 'showing tablet'], ['p_sign', '書類にサイン', '書類にサインしている', 'signing a document', 'signing document'],
  ['p_videocall', 'ビデオ会議', 'ノート PC でビデオ会議をしている', 'on a video call with a laptop', 'video call'], ['p_headset', '電話応対', 'ヘッドセットで電話応対をしている', 'answering calls with a headset', 'headset call'],
  ['p_wheel', '車いすを押す', '車いすを押している', 'pushing a wheelchair', 'pushing wheelchair'], ['p_measure', '寸法を測る', 'メジャーで寸法を測っている', 'measuring with a tape measure', 'measuring'],
  ['p_inspect', '品物を確かめる', '品物を手に取って確かめている', 'inspecting an item closely', 'inspecting'], ['p_teachboard', '黒板の前で教える', '黒板の前で教えている', 'teaching in front of a blackboard', 'teaching at blackboard'],
  ['p_cheers2', 'グラスを合わせる', 'グラスを軽く合わせている', 'clinking glasses together', 'clinking glasses'], ['p_hold_dish', '料理を持って見せる', '料理を両手で持って見せている', 'presenting a dish with both hands', 'presenting dish'],
  ['p_drink', '飲む', '飲み物を飲んでいる', 'taking a sip of a drink', 'drinking'], ['p_lean_car', '車にもたれる', '車にもたれている', 'leaning against a car', 'leaning on car']])
_order('pose', [('立つ', ['p_stand', 'p_contra', 'p_arms', 'p_hip', 'p_pocket', 'p_lean', 'p_deskl', 'p_lean_car', 'p_kime', 'p_model']),
  ('座る・くつろぐ', ['p_sit', 'p_cross', 'p_floor', 'p_stairs', 'p_squat', 'p_kneel', 'p_relax', 'p_nap', 'p_beachsit']),
  ('動く', ['p_walk', 'p_coffeewalk', 'p_run', 'p_jump', 'p_armsup', 'p_stretch', 'p_dance', 'p_bike', 'p_hike', 'p_umb', 'p_skate', 'p_lookback']),
  ('あいさつ・気持ち', ['p_lookup', 'p_window', 'p_wave', 'p_point', 'p_bow', 'p_bowdeep', 'p_curtsey', 'p_shake', 'p_high5', 'p_hug', 'p_toast', 'p_cheers2', 'p_clap', 'p_cheer', 'p_heart', 'p_hheart', 'p_think']),
  ('仕事', ['p_talk', 'p_pc', 'p_videocall', 'p_headset', 'p_write', 'p_sign', 'p_explain', 'p_present2', 'p_tabletshow', 'p_whiteboard', 'p_teachboard', 'p_guide', 'p_phone', 'p_carry', 'p_check', 'p_inspect', 'p_measure', 'p_scan', 'p_drive', 'p_wheel', 'p_serve', 'p_tray', 'p_tea']),
  ('暮らし・趣味', ['p_read', 'p_cup', 'p_drink', 'p_eat', 'p_cook', 'p_hold_dish', 'p_selfie', 'p_photo', 'p_guitar', 'p_sing', 'p_paint', 'p_water', 'p_shopbag', 'p_pet', 'p_hold2', 'p_yoga', 'p_breath']),
  ('スポーツ・水辺', ['p_cheerup', 'p_swing', 'p_throw', 'p_kick', 'p_shoot', 'p_kamae', 'p_ballet', 'p_swim', 'p_splash', 'p_surf', 'p_float'])])
_ext('top', [['tp_tank', 'タンクトップ（重ね着）', 'シャツの下に重ねたタンクトップ', 'a tank top layered under an open shirt', 'layered tank top'], ['tp_jersey', 'ジャージ', 'ジャージの上着', 'a track jacket', 'track jacket'],
  ['tp_rugby', 'ラガーシャツ', 'ラガーシャツ', 'a rugby shirt', 'rugby shirt'], ['tp_band', 'バンドカラーシャツ', 'バンドカラーシャツ', 'a band-collar shirt', 'band collar shirt'],
  ['tp_ox', 'オックスフォードシャツ', 'オックスフォードのボタンダウンシャツ', 'an oxford button-down shirt', 'oxford shirt'], ['tp_cable', 'ケーブルニット', 'ケーブル編みのニット', 'a cable-knit sweater', 'cable knit sweater'],
  ['tp_puff', 'パフスリーブ', 'パフスリーブのブラウス', 'a puff-sleeve blouse', 'puff sleeve blouse'], ['tp_satin', 'サテンのシャツ', 'つやのあるサテンのシャツ', 'a glossy satin shirt', 'satin shirt'],
  ['tp_mock', 'モックネック', 'モックネックのカットソー', 'a mock-neck top', 'mock neck top'], ['tp_border', 'ボーダーのカットソー', 'ボーダーのカットソー', 'a striped long-sleeve tee', 'striped tee']])
_fo('top', ['tp_puff'])
_ext('outer', [['ot_longcard', 'ロングカーディガン', 'ロングカーディガン', 'a long cardigan', 'long cardigan'], ['ot_downvest', 'ダウンベスト', 'ダウンベスト', 'a down vest', 'down vest'],
  ['ot_tweed', 'ツイードジャケット', 'ツイードジャケット', 'a tweed jacket', 'tweed jacket'], ['ot_varsity', 'スタジャン', 'スタジャン', 'a varsity jacket', 'varsity jacket'],
  ['ot_shirt', 'シャツをはおる', 'シャツを上着のようにはおる', 'an overshirt worn as a light jacket', 'overshirt'], ['ot_boa', 'ボアジャケット', 'もこもこのボアジャケット', 'a fluffy fleece boa jacket', 'sherpa jacket'],
  ['ot_field', 'フィールドジャケット', 'ポケットの多いフィールドジャケット', 'a utility field jacket with pockets', 'field jacket'], ['ot_cardigan', 'カーディガンをはおる', 'カーディガンを肩にはおる', 'a cardigan draped over the shoulders', 'draped cardigan']])
_ext('bottom', [['bt_skinny', 'スキニーパンツ', 'スキニーパンツ', 'skinny trousers', 'skinny pants'], ['bt_boot', 'ブーツカット', 'ブーツカットのパンツ', 'bootcut trousers', 'bootcut pants'],
  ['bt_half', 'ハーフパンツ', 'ひざ丈のハーフパンツ', 'knee-length shorts', 'knee length shorts'], ['bt_baker', 'ベイカーパンツ', 'ベイカーパンツ', 'baker pants', 'baker pants'],
  ['bt_tuck', 'タックパンツ', 'タックの入ったパンツ', 'pleated trousers', 'pleated trousers'], ['bt_midi', 'ミディスカート', 'ふくらはぎ丈のミディスカート', 'a midi skirt', 'midi skirt'],
  ['bt_satin', 'サテンスカート（ひざ下）', 'つやのあるサテンスカート（ひざ下）', 'a glossy satin skirt below the knee', 'satin midi skirt'], ['bt_corduroy', 'コーデュロイパンツ', 'コーデュロイのパンツ', 'corduroy trousers', 'corduroy pants']])
_fo('bottom', ['bt_midi', 'bt_satin'])
_ext('dress', [['dr_lace', 'レースのワンピース', 'レースのワンピース（ひざ下）', 'a below-the-knee lace dress', 'lace dress'], ['dr_sweat', 'スウェットワンピース', 'スウェットのワンピース', 'a relaxed sweatshirt dress', 'sweatshirt dress'],
  ['dr_pleat', 'プリーツワンピース', 'プリーツのワンピース（ひざ下）', 'a pleated midi dress', 'pleated dress'], ['dr_check', 'チェックのワンピース', 'チェックのワンピース（ひざ下）', 'a checked midi dress', 'checked dress']])
_ext('shoes', [['sh_platform', '厚底シューズ', '厚底のシューズ', 'platform shoes', 'platform shoes'], ['sh_dad', 'ダッドスニーカー', 'ボリュームのあるダッドスニーカー', 'chunky dad sneakers', 'chunky sneakers'],
  ['sh_strap', 'ストラップシューズ', 'ストラップシューズ', 'strap shoes', 'strap shoes'], ['sh_beach', 'ビーチサンダル', 'ビーチサンダル', 'flip-flops', 'flip flops'],
  ['sh_deck', 'デッキシューズ', 'デッキシューズ', 'boat shoes', 'boat shoes'], ['sh_work', 'ワークブーツ', 'ワークブーツ', 'work boots', 'work boots'],
  ['sh_slipper', 'スリッパ', 'ルームスリッパ', 'house slippers', 'slippers'], ['sh_monk', 'モンクストラップ', 'モンクストラップの革靴', 'monk-strap leather shoes', 'monk strap shoes']])
_ext('rel', [['rl_client', '取引先', '取引先どうしの', 'business partners from different companies', 'business partners'], ['rl_interview', '面接官と応募者', '面接官と応募者の', 'an interviewer and a candidate', 'interviewer and candidate'],
  ['rl_carer', '介護スタッフと利用者', '介護スタッフと利用者の', 'a caregiver and an elderly client', 'caregiver and client'], ['rl_doc', '医師と患者', '医師と患者の', 'a doctor and a patient', 'doctor and patient'],
  ['rl_guest', 'スタッフと宿泊客', 'スタッフと宿泊客の', 'hotel staff and a guest', 'staff and guest'], ['rl_neighbor', 'ご近所どうし', 'ご近所どうしの', 'neighbors', 'neighbors']])
_ext('acc', [['ac_lanyard', '首から下げた社員証', '首から下げた社員証', 'an ID badge on a lanyard', 'id lanyard'], ['ac_hairtie', '手首のヘアゴム', '手首のヘアゴム', 'a hair tie on the wrist', 'hair tie on wrist'],
  ['ac_pochette', 'ポシェット', '小さなポシェット', 'a small crossbody pochette', 'pochette'], ['ac_basket', 'かごバッグ', 'かごバッグ', 'a woven basket bag', 'basket bag'],
  ['ac_bucket', 'バケットハット', 'バケットハット', 'a bucket hat', 'bucket hat'], ['ac_fedora', '中折れ帽', '中折れ帽', 'a fedora', 'fedora'],
  ['ac_bandana', 'バンダナ', 'バンダナ', 'a bandana', 'bandana'], ['ac_armcover', '腕カバー', '作業用の腕カバー', 'protective sleeve covers', 'sleeve covers']])
_ext('item', [['i_card', '名刺', '名刺', 'a business card', 'business card'], ['i_pointer', '指し棒', '指し棒', 'a pointer stick', 'pointer'], ['i_keys', '鍵', '新しい家の鍵', 'a set of keys', 'keys'],
  ['i_tape', 'メジャー', 'メジャー', 'a tape measure', 'tape measure'], ['i_kettle', 'ドリップポット', 'コーヒーのドリップポット', 'a pour-over kettle', 'pour over kettle'],
  ['i_menu', 'メニュー', 'メニュー表', 'a menu', 'menu'], ['i_ordertab', '注文用の端末', '注文用の端末', 'an order-taking tablet', 'order tablet'],
  ['i_megaphone', 'メガホン', 'メガホン', 'a megaphone', 'megaphone'], ['i_flag', '小さな旗', '案内用の小さな旗', 'a small tour guide flag', 'tour flag'],
  ['i_trophy', 'トロフィー', 'トロフィー', 'a trophy', 'trophy'], ['i_certificate', '賞状', '賞状', 'a certificate', 'certificate'],
  ['i_plant', '鉢植え', '小さな鉢植え', 'a small potted plant', 'potted plant'], ['i_wrap', '花のラッピング', 'ラッピングした花', 'a wrapped bouquet', 'wrapped bouquet'],
  ['i_blueprint', '図面', '丸めた図面', 'rolled-up blueprints', 'blueprints'], ['i_basket', '野菜のかご', '野菜を入れたかご', 'a basket of vegetables', 'vegetable basket']])

# ---- 動物・物・植物・風景・建物・内装・空想・図解・用途 ----
_ext('ani', [['an_shoebill', 'ハシビロコウ', 'ハシビロコウ', 'shoebill', 'shoebill'], ['an_kingfisher', 'カワセミ', 'カワセミ', 'kingfisher', 'kingfisher'],
  ['an_sparrow', 'スズメ', 'スズメ', 'sparrow', 'sparrow'], ['an_goat', 'ヤギ', 'ヤギ', 'goat', 'goat'], ['an_donkey', 'ロバ', 'ロバ', 'donkey', 'donkey'],
  ['an_hen', 'ニワトリ', 'ニワトリ', 'hen', 'hen'], ['an_duck', 'アヒル', 'アヒル', 'duck', 'duck'], ['an_momonga', 'モモンガ', 'モモンガ', 'flying squirrel', 'flying squirrel'],
  ['an_chinchilla', 'チンチラ', 'チンチラ', 'chinchilla', 'chinchilla'], ['an_guinea', 'モルモット', 'モルモット', 'guinea pig', 'guinea pig'],
  ['an_lizard', 'トカゲ', 'トカゲ', 'lizard', 'lizard'], ['an_chameleon', 'カメレオン', 'カメレオン', 'chameleon', 'chameleon'],
  ['an_crab', 'カニ', 'カニ', 'crab', 'crab'], ['an_seaturtle', 'ウミガメ', 'ウミガメ', 'sea turtle', 'sea turtle'], ['an_manta', 'マンタ', 'マンタ', 'manta ray', 'manta ray'],
  ['an_clown', 'クマノミ', 'クマノミ', 'clownfish', 'clownfish'], ['an_gardeneel', 'チンアナゴ', 'チンアナゴ', 'garden eel', 'garden eel'],
  ['an_polar', 'ホッキョクグマ', 'ホッキョクグマ', 'polar bear', 'polar bear'], ['an_gorilla', 'ゴリラ', 'ゴリラ', 'gorilla', 'gorilla'],
  ['an_cheetah', 'チーター', 'チーター', 'cheetah', 'cheetah'], ['an_zebra', 'シマウマ', 'シマウマ', 'zebra', 'zebra'], ['an_rhino', 'サイ', 'サイ', 'rhinoceros', 'rhinoceros'],
  ['an_kangaroo', 'カンガルー', 'カンガルー', 'kangaroo', 'kangaroo'], ['an_peacock', 'クジャク', 'クジャク', 'peacock', 'peacock'],
  ['an_humming', 'ハチドリ', 'ハチドリ', 'hummingbird', 'hummingbird'], ['an_bee', 'ミツバチ', 'ミツバチ', 'honeybee', 'honeybee'],
  ['an_firefly', 'ホタル', 'ホタル', 'firefly', 'firefly'], ['an_dragonfly', 'トンボ', 'トンボ', 'dragonfly', 'dragonfly'], ['an_koi', '錦鯉', '錦鯉', 'koi carp', 'koi']])
_ext('otype', [['ob_appliance', 'キッチン家電', 'キッチン家電', 'a kitchen appliance', 'kitchen appliance'], ['ob_speaker', 'スマートスピーカー', 'スマートスピーカー', 'a smart speaker', 'smart speaker'],
  ['ob_earbuds', 'ワイヤレスイヤホン', 'ワイヤレスイヤホンとケース', 'wireless earbuds with their case', 'wireless earbuds'], ['ob_tablet', 'タブレット', 'タブレット', 'a tablet', 'tablet'],
  ['ob_keyboard', 'キーボード', 'キーボード', 'a keyboard', 'keyboard'], ['ob_wallet', '財布', '革の財布', 'a leather wallet', 'leather wallet'],
  ['ob_sunglass', 'サングラス', 'サングラス', 'a pair of sunglasses', 'sunglasses'], ['ob_lipstick', '口紅', '口紅', 'a lipstick', 'lipstick'],
  ['ob_nail', 'マニキュア', 'マニキュアのびん', 'nail polish bottles', 'nail polish'], ['ob_cream', 'クリームのびん', 'クリームのびん', 'a jar of face cream', 'cream jar'],
  ['ob_can', '缶の飲み物', '缶の飲み物', 'a beverage can', 'beverage can'], ['ob_beans', 'コーヒー豆の袋', 'コーヒー豆の袋', 'a bag of coffee beans', 'coffee bean bag'],
  ['ob_sweetsbox', 'お菓子の箱', 'お菓子の箱', 'a box of sweets', 'sweets box'], ['ob_winebottle', 'ワインのボトル', 'ワインのボトル', 'a wine bottle', 'wine bottle'],
  ['ob_sakebottle', '日本酒の瓶', '日本酒の一升瓶', 'a large bottle of sake', 'sake bottle'], ['ob_sofa', 'ソファ', 'ソファ', 'a sofa', 'sofa'],
  ['ob_cookware', '調理器具', '鍋とフライパン', 'pots and pans', 'cookware'], ['ob_tumbler', 'タンブラー', 'タンブラー', 'a tumbler', 'tumbler'],
  ['ob_tshirt', 'たたんだ T シャツ', 'たたんだ T シャツ', 'a folded T-shirt', 'folded t-shirt'], ['ob_ring', '指輪', '指輪', 'a ring', 'ring'],
  ['ob_cardcase', '名刺入れ', '名刺入れ', 'a business card holder', 'card holder'], ['ob_namecard', '名刺', '名刺', 'business cards', 'business cards'],
  ['ob_brochure', 'パンフレット', 'パンフレット', 'a brochure', 'brochure'], ['ob_ticket', 'チケット', 'チケット', 'tickets', 'tickets'],
  ['ob_houseplant', '観葉植物の鉢', '観葉植物の鉢', 'a potted houseplant', 'potted plant'], ['ob_soap', '手作り石けん', '手作り石けん', 'handmade soaps', 'handmade soap'],
  ['ob_bike', '自転車（商品）', '自転車', 'a bicycle', 'bicycle'], ['ob_robotcleaner', 'ロボット掃除機', 'ロボット掃除機', 'a robot vacuum', 'robot vacuum']])
_ext('plant', [['pl_gerbera', 'ガーベラ', 'ガーベラ', 'gerberas', 'gerbera'], ['pl_botan', '牡丹', '牡丹', 'peonies', 'peony'], ['pl_kiku', '菊', '菊', 'chrysanthemums', 'chrysanthemum'],
  ['pl_orchid', '胡蝶蘭', '胡蝶蘭', 'moth orchids', 'phalaenopsis orchid'], ['pl_poinsettia', 'ポインセチア', 'ポインセチア', 'poinsettias', 'poinsettia'],
  ['pl_matsu', '松', '松の木', 'pine trees', 'pine tree'], ['pl_palm', 'ヤシの木', 'ヤシの木', 'palm trees', 'palm trees'], ['pl_olive', 'オリーブ', 'オリーブの木', 'an olive tree', 'olive tree'],
  ['pl_euca', 'ユーカリ', 'ユーカリ', 'eucalyptus', 'eucalyptus'], ['pl_dried', 'ドライフラワー', 'ドライフラワー', 'dried flowers', 'dried flowers'],
  ['pl_kokedama', '苔玉', '苔玉', 'kokedama moss balls', 'kokedama'], ['pl_momo', '桃の花', '桃の花', 'peach blossoms', 'peach blossoms'],
  ['pl_kinmoku', '金木犀', '金木犀', 'fragrant orange osmanthus', 'osmanthus'], ['pl_wild', '野の花', '野の花', 'wildflowers', 'wildflowers'],
  ['pl_kasumi', 'かすみ草', 'かすみ草', "baby's breath", 'gypsophila'], ['pl_suzuran', 'スズラン', 'スズラン', 'lily of the valley', 'lily of the valley'],
  ['pl_clover', 'クローバー', 'クローバー', 'clover', 'clover'], ['pl_mari', 'マリーゴールド', 'マリーゴールド', 'marigolds', 'marigold']])
_ext('terrain', [['tr_rocky', '岩場の海岸', '岩場の海岸', 'a rocky coastline', 'rocky coast'], ['tr_pass', '峠道', '山の峠道', 'a winding mountain pass', 'mountain pass'],
  ['tr_plateau', '高原', '高原', 'a highland plateau', 'plateau'], ['tr_ranch', '牧場', '牧場', 'a pastoral ranch', 'ranch'], ['tr_orchard', '果樹園', '果樹園', 'an orchard', 'orchard'],
  ['tr_tea', '茶畑', '茶畑', 'rolling green tea fields', 'tea plantation'], ['tr_aurora', 'オーロラ', 'オーロラの夜空', 'the northern lights over a snowy landscape', 'aurora'],
  ['tr_stars', '満天の星', '満天の星空', 'a sky full of stars over the land', 'starry sky'], ['tr_tidal', '干潟', '干潟', 'a tidal flat', 'tidal flat'],
  ['tr_spring', '湧き水', '澄んだ湧き水', 'a crystal-clear spring', 'clear spring'], ['tr_onsen', '温泉の湯けむり', '湯けむりの温泉地', 'a hot-spring area with rising steam', 'hot spring steam'],
  ['tr_lavender', 'ラベンダー畑', 'ラベンダー畑', 'lavender fields', 'lavender field'], ['tr_sunflower', 'ひまわり畑', 'ひまわり畑', 'sunflower fields', 'sunflower field']])
_ext('btype', [['bt_bldg', 'オフィスビル（外観）', 'オフィスビルの外観', 'an office building exterior', 'office building exterior'], ['bt_entrance', '会社のエントランス', '会社のエントランス', 'a company entrance hall', 'company entrance'],
  ['bt_break', '休憩室', 'くつろげる休憩室', 'a cozy staff break room', 'break room'], ['bt_canteen', '社員食堂', '明るい社員食堂', 'a bright company cafeteria', 'cafeteria'],
  ['bt_callc', 'コールセンター', 'コールセンター', 'a call center', 'call center'], ['bt_dc', 'データセンター', 'データセンター', 'a data center', 'data center'],
  ['bt_clean', 'クリーンルーム', 'クリーンルーム', 'a cleanroom', 'cleanroom'], ['bt_hospital', '病院（外観）', '病院の外観', 'a hospital exterior', 'hospital exterior'],
  ['bt_dental', '歯科医院', '歯科医院の待合室', 'a dental clinic waiting room', 'dental clinic'], ['bt_pharmacy', '薬局', '薬局', 'a pharmacy', 'pharmacy'],
  ['bt_salon', '美容室', '美容室', 'a hair salon', 'hair salon'], ['bt_gym', 'ジム', 'ジム', 'a fitness gym', 'gym'], ['bt_modelroom', 'モデルルーム', 'マンションのモデルルーム', 'a show apartment', 'model room'],
  ['bt_hotelroom', 'ホテルの客室', 'ホテルの客室', 'a hotel guest room', 'hotel room'], ['bt_wedhall', '結婚式場', '結婚式場', 'a wedding venue', 'wedding venue'],
  ['bt_hall', 'コンサートホール', 'コンサートホール', 'a concert hall', 'concert hall'], ['bt_stadium', 'スタジアム', 'スタジアム', 'a stadium', 'stadium'],
  ['bt_parking', '駐車場', '駐車場', 'a parking lot', 'parking lot'], ['bt_gas', 'ガソリンスタンド', 'ガソリンスタンド', 'a gas station', 'gas station'],
  ['bt_evst', '充電ステーション', '電気自動車の充電ステーション', 'an EV charging station', 'ev charging station'], ['bt_conv', 'コンビニ', 'コンビニ', 'a convenience store', 'convenience store'],
  ['bt_super', 'スーパー', 'スーパーの売り場', 'a supermarket aisle', 'supermarket'], ['bt_market', '市場', 'にぎやかな市場', 'a bustling market', 'market'],
  ['bt_roofg', '屋上庭園', '屋上庭園', 'a rooftop garden', 'rooftop garden'], ['bt_bedroom', '寝室', '寝室', 'a bedroom', 'bedroom'], ['bt_study', '書斎', '書斎', 'a home study', 'home study'],
  ['bt_bath', 'バスルーム', 'バスルーム', 'a bathroom', 'bathroom'], ['bt_genkan', '玄関', '家の玄関', 'a home entryway', 'entryway'], ['bt_atelier', '工房', 'ものづくりの工房', 'a craft workshop', 'workshop'],
  ['bt_chashitsu', '茶室', '茶室', 'a Japanese tea room', 'tea room'], ['bt_church', '教会', '教会', 'a church', 'church'], ['bt_windmill', '風車', '風車', 'a windmill', 'windmill'],
  ['bt_solar', '太陽光発電', '太陽光パネルの並ぶ発電所', 'a solar farm', 'solar farm'], ['bt_windfarm', '風力発電', '風力発電の風車', 'wind turbines', 'wind turbines'],
  ['bt_dam', 'ダム', 'ダム', 'a dam', 'dam'], ['bt_factnight', '工場の夜景', '工場の夜景', 'an industrial complex lit up at night', 'factory night view'],
  ['bt_lighthouse', '灯台', '灯台', 'a lighthouse', 'lighthouse'], ['bt_tunnel', 'トンネル', 'トンネル', 'a tunnel', 'tunnel']])
_order('btype', [('仕事', ['bt_office', 'bt_bldg', 'bt_entrance', 'bt_meet', 'bt_class', 'bt_break', 'bt_canteen', 'bt_callc', 'bt_dc', 'bt_factory', 'bt_clean', 'bt_ware', 'bt_lab', 'bt_atelier']),
  ('店・サービス', ['bt_shop', 'bt_cafe', 'bt_rest', 'bt_bakery', 'bt_florist', 'bt_books', 'bt_salon', 'bt_gym', 'bt_conv', 'bt_super', 'bt_market', 'bt_pharmacy', 'bt_dental', 'bt_hospital', 'bt_gas', 'bt_evst', 'bt_parking']),
  ('住まい', ['bt_house', 'bt_living', 'bt_kitchen', 'bt_bedroom', 'bt_study', 'bt_bath', 'bt_genkan', 'bt_wa', 'bt_modelroom', 'bt_kominka', 'bt_log', 'bt_treeh', 'bt_roofg']),
  ('ホテル・式場・ホール', ['bt_lobby', 'bt_hotelroom', 'bt_ryokan', 'bt_wedhall', 'bt_hall', 'bt_stadium', 'bt_lib', 'bt_museum', 'bt_aqua', 'bt_amuse', 'bt_sento']),
  ('街・交通', ['bt_tower', 'bt_arcade', 'bt_yatai', 'bt_night', 'bt_town', 'bt_harbor', 'bt_bridge', 'bt_station', 'bt_subway', 'bt_airport', 'bt_tunnel', 'bt_lighthouse']),
  ('和・歴史・祈り', ['bt_temple', 'bt_shrine', 'bt_castle', 'bt_chashitsu', 'bt_western', 'bt_euro', 'bt_church', 'bt_windmill']),
  ('エネルギー・インフラ', ['bt_solar', 'bt_windfarm', 'bt_dam', 'bt_factnight']),
  ('未来・空想', ['bt_future', 'bt_spacebase'])])
_ext('istyle', [['is_hotel', 'ホテルライク', 'ホテルのような上質な内装', 'a refined hotel-like interior', 'hotel-like interior'], ['is_japandi', 'ジャパンディ', '和と北欧をまぜた内装', 'a Japandi interior blending Japanese and Scandinavian', 'japandi interior'],
  ['is_korean', '韓国風', '白とベージュの韓国風の内装', 'a Korean-style interior in white and beige', 'korean style interior'], ['is_mid', 'ミッドセンチュリー', 'ミッドセンチュリーの内装', 'a mid-century modern interior', 'mid century modern'],
  ['is_med', '地中海風', '白い壁と青の地中海風の内装', 'a Mediterranean interior with white walls and blue accents', 'mediterranean interior'], ['is_asian', 'アジアンリゾート', 'アジアンリゾートの内装', 'an Asian resort-style interior', 'asian resort interior'],
  ['is_shabby', 'シャビーシック', 'シャビーシックの内装', 'a shabby chic interior', 'shabby chic'], ['is_mono', 'モノトーン', 'モノトーンの内装', 'a monochrome interior', 'monochrome interior'],
  ['is_brook', 'ブルックリン風', 'れんがと古材のブルックリン風の内装', 'a Brooklyn-style interior with brick and reclaimed wood', 'brooklyn style interior'], ['is_cafe', 'カフェ風', 'カフェのような内装', 'a cafe-like interior', 'cafe style interior']])
_ext('crtype', [['cr_pegasus', 'ペガサス', 'ペガサス', 'pegasus', 'pegasus'], ['cr_turtleisland', '島を背負った大亀', '背中に島を乗せた大きな亀', 'giant turtle carrying an island on its back', 'island turtle'],
  ['cr_yeti', '雪男（やさしい）', 'やさしい雪男', 'gentle yeti', 'friendly yeti'], ['cr_babydragon', '小さなドラゴン', '手のひらサイズのドラゴン', 'palm-sized baby dragon', 'tiny dragon'],
  ['cr_gembird', '宝石の鳥', '宝石でできた鳥', 'bird made of gemstones', 'gemstone bird'], ['cr_mechbird', '機械の鳥', 'ぜんまい仕掛けの鳥', 'clockwork mechanical bird', 'clockwork bird'],
  ['cr_star', '星の生き物', '星のかけらの生き物', 'creature made of stardust', 'stardust creature'], ['cr_shadow', '影の生き物', 'やわらかな影の生き物', 'soft shadow creature', 'shadow creature'],
  ['cr_gargoyle', 'ガーゴイル', 'ガーゴイル', 'gargoyle', 'gargoyle'], ['cr_wyvern', 'ワイバーン', 'ワイバーン', 'wyvern', 'wyvern'],
  ['cr_komainu', '狛犬（守り神）', '守り神の狛犬', 'guardian komainu lion-dog', 'komainu guardian'], ['cr_baku', '獏', '夢を食べる獏', 'dream-eating baku', 'baku'],
  ['cr_tengu', '天狗', '天狗', 'tengu mountain spirit', 'tengu'], ['cr_orb', '光る球の AI', 'ふわふわ浮かぶ光る球の AI', 'glowing floating orb AI companion', 'floating ai orb'],
  ['cr_mascot', 'マスコットのロボット', '丸いマスコットのロボット', 'round mascot robot', 'mascot robot']])
_ext('dtype', [['dt_swim', '業務フロー（担当ごと）', '担当ごとに分けた業務フロー', 'a swimlane process diagram divided by role', 'swimlane diagram'],
  ['dt_gantt', 'スケジュール表（ガント風）', 'ガントチャート風のスケジュール', 'a Gantt-style schedule chart', 'gantt chart'], ['dt_journey', 'カスタマージャーニー', 'お客さまの体験の流れの図', 'a customer journey map', 'customer journey map'],
  ['dt_bizmodel', 'ビジネスモデル図', 'お金とモノの流れのビジネスモデル図', 'a business model diagram showing flows of money and goods', 'business model diagram'],
  ['dt_matrix', '2×2のマトリクス', '2×2のマトリクス', 'a 2×2 matrix', '2x2 matrix'], ['dt_fishbone', 'フィッシュボーン（原因の図）', '原因を整理するフィッシュボーン図', 'a fishbone cause-and-effect diagram', 'fishbone diagram'],
  ['dt_logic', 'ロジックツリー', 'ロジックツリー', 'a logic tree', 'logic tree'], ['dt_steps', 'ステップ（階段）', '階段のように上がるステップの図', 'a staircase-style step diagram', 'step diagram'],
  ['dt_check', 'チェックリスト', 'チェックリストのイラスト', 'a checklist illustration', 'checklist'], ['dt_safety', '安全標識風', '安全標識のような図', 'a safety-sign style graphic', 'safety sign'],
  ['dt_caution', '注意喚起のポスター', '注意をよびかけるポスター風の図', 'a caution poster style graphic', 'caution poster'], ['dt_exploded', '分解図', '部品を分けて見せる分解図', 'an exploded-view diagram', 'exploded view'],
  ['dt_cross', '断面図', '中のしくみを見せる断面図', 'a cutaway cross-section diagram', 'cross section'], ['dt_floormap', '案内図（フロアマップ）', '施設のフロアマップ', 'a facility floor map', 'floor map'],
  ['dt_route', '道順の地図', '道順を示す地図', 'a route map showing directions', 'route map'], ['dt_sign', '案内サイン', 'ピクトグラムの案内サイン', 'a wayfinding sign with pictograms', 'wayfinding sign'],
  ['dt_zukan', '図鑑の1ページ', '図鑑の1ページ', 'an illustrated encyclopedia page', 'encyclopedia page'], ['dt_wb', 'ホワイトボードの図', 'ホワイトボードに手描きした図', 'a hand-drawn whiteboard diagram', 'whiteboard sketch'],
  ['dt_sketchnote', '手描きのメモ図', '手描きのメモのような図（スケッチノート）', 'a hand-drawn sketchnote', 'sketchnote'], ['dt_kpi', '数字を大きく見せる枠', '大きな数字を入れる枠のある図（数字は後で入れる）', 'a layout with large empty boxes for key figures, numbers added later', 'kpi layout']])
_ext('purpose', [['pu_estate', '物件の写真（不動産）', '不動産の物件紹介の写真。広さと明るさが伝わるように', 'a real estate listing photo that conveys space and brightness', 'real estate listing photo'],
  ['pu_tour', '観光パンフレット', '観光パンフレットの写真。行ってみたくなるように', 'a tourism brochure image that makes people want to visit', 'tourism brochure'],
  ['pu_teach', '教材の挿絵', '教材の挿絵。要点がひと目で分かるように', 'an illustration for teaching materials with the key point clear at a glance', 'educational illustration'],
  ['pu_safety', '安全・衛生のポスター', '職場の安全や衛生のポスター。遠くからも分かるように', 'a workplace safety poster readable from a distance', 'safety poster'],
  ['pu_expo', '展示会のパネル', '展示会のパネル。遠くからも目立つように', 'an eye-catching exhibition panel', 'exhibition panel'],
  ['pu_package', 'パッケージのデザイン案', '商品パッケージのデザイン案', 'a product packaging design concept', 'packaging design'],
  ['pu_press', 'プレスリリースの画像', 'プレスリリースに使う、内容が伝わる画像', 'a clear, informative image for a press release', 'press release image'],
  ['pu_app', 'アプリの中のイラスト', 'アプリの画面に入れる、シンプルなイラスト', 'a simple illustration for an app screen', 'app illustration'],
  ['pu_clinic', '医院・介護の案内', '医院や介護施設の案内に使う、安心感のある画像', 'a reassuring image for a clinic or care facility guide', 'clinic guide image'],
  ['pu_recipe', 'レシピの写真', 'レシピに使う料理の写真。作り方がイメージできるように', 'a recipe photo that helps people imagine making it', 'recipe photo'],
  ['pu_car', '車の広告・カタログ', '車の広告やカタログの写真。形と質感がよく分かるように', 'a car advertisement or catalog photo showing form and finish', 'car catalog photo'],
  ['pu_cf', 'クラウドファンディング', 'クラウドファンディングのページの画像。思いが伝わるように', 'a crowdfunding page image that conveys the story', 'crowdfunding image']])
_order('purpose', [('仕事・学び', ['pu_slide', 'pu_doc', 'pu_teach', 'pu_news', 'pu_recruit', 'pu_report', 'pu_onlinebg', 'pu_safety', 'pu_press', 'pu_app']),
  ('お店・商品・広告', ['pu_product', 'pu_ad', 'pu_web', 'pu_event', 'pu_expo', 'pu_package', 'pu_pop', 'pu_menu', 'pu_recipe', 'pu_car', 'pu_estate', 'pu_tour', 'pu_clinic', 'pu_hairc', 'pu_nailc', 'pu_profile', 'pu_cf']),
  ('暮らし・SNS', ['pu_icon', 'pu_post', 'pu_story', 'pu_wall', 'pu_pcwall', 'pu_blog', 'pu_thumb', 'pu_memory', 'pu_petmemo', 'pu_room', 'pu_coord', 'pu_stream']),
  ('季節のあいさつ・お祝い', ['pu_nenga', 'pu_summer', 'pu_xmas', 'pu_bday', 'pu_wed', 'pu_bridal', 'pu_thanks', 'pu_invite']),
  ('創作・グッズ', ['pu_cover', 'pu_illust', 'pu_chara', 'pu_cosref', 'pu_card', 'pu_book', 'pu_game', 'pu_sticker', 'pu_goods', 'pu_logo', 'pu_music'])])

# ---- 動画の動き ----
_vext('mvfood', [['mf_sizzle', 'じゅうじゅう焼ける', '鉄板の上でじゅうじゅう焼ける', 'sizzles on a hot plate'], ['mf_bubble', '泡が立ちのぼる', '細かい泡が立ちのぼる', 'tiny bubbles rise up'],
  ['mf_ice', '氷がからんと鳴る', 'グラスの氷が回って、からんと鳴る', 'ice cubes swirl and clink in the glass'], ['mf_cheese', 'チーズがのびる', 'チーズがのびる', 'melted cheese stretches'],
  ['mf_dust', '粉砂糖がふる', '粉砂糖がふわりとふる', 'powdered sugar is dusted on top'], ['mf_lift', '箸で持ち上げる', '箸で麺を持ち上げる', 'noodles are lifted with chopsticks'],
  ['mf_slow', 'ゆっくり注がれる', '飲み物がスローで注がれる', 'a drink is poured in slow motion'], ['mf_plate', '盛り付けられる', '一品ずつ盛り付けられていく', 'the dish is plated piece by piece'],
  ['mf_toss', '具材が宙を舞う', 'フライパンの具材が宙を舞う', 'ingredients are tossed in a pan'], ['mf_latte', 'ラテアートが描かれる', 'ミルクでラテアートが描かれる', 'latte art is poured with milk']])
_vext('mvv', [['mv_stop', '止まる', 'ゆっくり止まる', 'slows to a stop'], ['mv_land', '着陸する', '着陸する', 'touches down on the runway'], ['mv_dock', '港に着く', '港に着く', 'pulls into the harbor'],
  ['mv_tunnel', 'トンネルを抜ける', 'トンネルを抜ける', 'emerges from a tunnel'], ['mv_bridge', '橋を渡る', '橋を渡る', 'crosses a bridge'], ['mv_door', 'ドアが開く', 'ドアが開く', 'its doors open'],
  ['mv_lights', 'ライトが点く', 'ライトが点く', 'its lights switch on'], ['mv_drift', 'ドリフトする', 'タイヤの煙を上げてドリフトする', 'drifts with tire smoke'],
  ['mv_lift', '荷物を持ち上げる', '荷物を持ち上げる', 'lifts its load'], ['mv_hover', '空中に浮かぶ', '空中でとどまる', 'hovers in the air']])
_vext('mva', [['ma_groom', '毛づくろい', '毛づくろいをする', 'grooms itself'], ['ma_yawn', 'あくび', '大きくあくびをする', 'yawns widely'], ['ma_walk', '歩く', 'とことこ歩く', 'trots along'],
  ['ma_look', 'カメラを見る', 'カメラをじっと見る', 'looks straight at the camera'], ['ma_dive', 'もぐる', '水にもぐる', 'dives into the water'], ['ma_cuddle', 'よりそう', 'よりそう', 'cuddles up close']])
_vext('mvobj', [['mo_unbox', '箱から取り出す', '箱から取り出される', 'is unboxed'], ['mo_splash', '水しぶき', '水しぶきの中に現れる', 'appears through a splash of water'],
  ['mo_color', '色が変わる', '色が順に変わる', 'changes color in sequence'], ['mo_use', '使われる', '手に取られて使われる', 'is picked up and used'], ['mo_parts', '部品が集まる', '部品が集まって形になる', 'assembles from floating parts']])
_vext('mvarch', [['mar_door', 'ドアが開く', 'ドアが開いて中が見える', 'the doors open to reveal the inside'], ['mar_season', '季節が変わる', '季節が順に変わる', 'the seasons change in sequence'],
  ['mar_rain', '雨が降る', '雨が降りはじめる', 'rain begins to fall'], ['mar_build', '建っていく', '建物が組み上がっていく', 'the building rises as it is constructed']])

# ---- おすすめセット（第5版）----
IMG_PRESETS += [
  # 料理・飲み物
  dict(id='pr_sushi', c='thing', name='カウンターの寿司', s=dict(kind='kfood', purpose='pu_menu', ar='a32', style='s_photo', shoot='sp_food', fdish='fd_sushi', fware='fw_wood', fprops=['fo_counter', 'fo_chop'], light='l_soft', angle='v_side', lens='z_85', dof='d_bokeh', tone='o_nat', mood=['m_lux'], real=['re_light'], avoid=['v_text'])),
  dict(id='pr_kaiseki', c='thing', name='季節の懐石料理', s=dict(kind='kfood', purpose='pu_tour', ar='a32', style='s_photo', shoot='sp_food', fdish='fd_kaiseki', fplate='fp_fine', fware='fw_lacquer', fprops=['fo_washi'], season='se_aut', light='l_win', angle='v_high', lens='z_50', dof='d_f8', tone='o_jp', mood=['m_lux', 'm_quiet'], avoid=['v_text'])),
  dict(id='pr_yakiniku', c='thing', name='焼肉の網（じゅうじゅう）', s=dict(kind='kfood', purpose='pu_ad', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_yakiniku', fstate=['fs_grill', 'fs_steam'], fprops=['fo_chop'], light='l_warm', angle='v_high', lens='z_35', dof='d_bokeh', tone='o_warm', mood=['m_energy'], real=['re_light'], avoid=['v_text'])),
  dict(id='pr_beer', c='thing', name='仕事帰りのビール', s=dict(kind='kfood', purpose='pu_pop', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_beer', fstate=['fs_foam', 'fs_drop'], fprops=['fo_counter'], bg='b_bar', time='t_night', light='l_warm', angle='v_eye', lens='z_85', dof='d_f14', tone='o_warm', mood=['m_cozy'], avoid=['v_text'])),
  dict(id='pr_latte', c='life', name='ラテアートの1杯', s=dict(kind='kfood', purpose='pu_post', ar='a11', style='s_photo', shoot='sp_food', fdish='fd_latte', fware='fw_mug', fprops=['fo_table'], fstate=['fs_steam'], bg='b_cafe', light='l_win', angle='v_top', lens='z_50', dof='d_bokeh', tone='o_film', mood=['m_calm', 'm_cozy'], real=['re_light'])),
  dict(id='pr_creamsoda', c='life', name='喫茶店のクリームソーダ', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_film', shoot='sp_food', fdish='fd_creamsoda', fstate=['fs_drop', 'fs_ice'], bg='b_kissa', light='l_win', angle='v_eye', lens='z_50', dof='d_bokeh', tone='o_film', mood=['m_retro'], era='er_showa')),
  dict(id='pr_afternoon', c='life', name='アフタヌーンティー', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_afternoon', fware='fw_teapot', fprops=['fo_cloth', 'fo_flower'], bg='b_lounge', light='l_win', angle='v_high', lens='z_35', dof='d_bokeh', tone='o_pastel', mood=['m_elegant'])),
  dict(id='pr_bento', c='work', name='お弁当（真上から・メニュー用）', s=dict(kind='kfood', purpose='pu_menu', ar='a43', style='s_photo', shoot='sp_food', fdish='fd_bento', fware='fw_wappa', fplate='fp_color', fprops=['fo_chop', 'fo_table'], light='l_soft', angle='v_top', lens='z_50', dof='d_deep', tone='o_nat', mood=['m_clean'], avoid=['v_text'])),
  dict(id='pr_recipe', c='work', name='レシピの工程（手元）', s=dict(kind='kfood', purpose='pu_recipe', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_nikujaga', fware='fw_donabe', fprops=['fo_tools', 'fo_hand'], fstate=['fs_steam'], bg='b_kitchen', light='l_win', angle='v_high', lens='z_35', dof='d_f8', tone='o_warm', mood=['m_warm'], real=['re_life'])),
  dict(id='pr_world', c='thing', name='世界の料理（パエリア）', s=dict(kind='kfood', purpose='pu_event', ar='a169', style='s_photo', shoot='sp_food', fdish='fd_paella', fplate='fp_family', fprops=['fo_ing', 'fo_napkin'], light='l_soft', angle='v_top', lens='z_24', dof='d_deep', tone='o_vivid', mood=['m_festive'], avoid=['v_text'])),
  dict(id='pr_nerikiri', c='season', name='季節の練り切り（和菓子）', s=dict(kind='kfood', purpose='pu_post', ar='a11', style='s_photo', shoot='sp_food', fdish='fd_nerikiri', fware='fw_wa', fprops=['fo_washi'], season='se_spr', light='l_win', angle='v_high', lens='z_macro', dof='d_bokeh', tone='o_jp', mood=['m_quiet'])),
  dict(id='pr_cocktail', c='thing', name='バーのカクテル', s=dict(kind='kfood', purpose='pu_menu', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_cocktail', fprops=['fo_bar', 'fo_dark'], fstate=['fs_drop'], bg='b_bar', time='t_night', light='l_spot', angle='v_eye', lens='z_85', dof='d_f14', tone='o_moody', mood=['m_lux'], avoid=['v_text'])),
  dict(id='pr_tacos', c='life', name='ホームパーティーのタコス', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_taco', fplate='fp_family', fprops=['fo_ing', 'fo_hand'], light='l_soft', angle='v_top', lens='z_35', tone='o_vivid', mood=['m_fun'], real=['re_life'])),
  dict(id='pr_xlb', c='thing', name='せいろの小籠包', s=dict(kind='kfood', purpose='pu_menu', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_xlb', fware='fw_seiro', fstate=['fs_steam'], fprops=['fo_chop'], light='l_back', angle='v_high', lens='z_85', dof='d_bokeh', tone='o_warm', mood=['m_warm'], avoid=['v_text'])),
  # 乗り物
  dict(id='pr_ev', c='work', name='充電中の電気自動車（広告）', s=dict(kind='kv', purpose='pu_car', ar='a169', style='s_photo', shoot='sp_prod', veh='vh_ev', vera='ve_mod', vcol=['vc_wh'], vfin='vf_gloss', vstate=['vs_charge'], vview='vw_34', bg='b_city', time='t_blue', light='l_mix', lens='z_50', dof='d_bokeh', tone='o_cool', mood=['m_future', 'm_clean'], avoid=['v_text'])),
  dict(id='pr_classiccar', c='thing', name='海沿いのクラシックカー', s=dict(kind='kv', purpose='pu_wall', ar='a169', style='s_film', veh='vh_convert', vera='ve_classic', vcol=['vc_rd'], vfin='vf_gloss', vhmove='vm_slow', vview='vw_side', bg='b_sea', time='t_gold', light='l_sunset', lens='z_85', motion='mo_pan', tone='o_film', mood=['m_retro'])),
  dict(id='pr_shinkansen', c='thing', name='田園を走る高速鉄道', s=dict(kind='kv', purpose='pu_tour', ar='a169', style='s_photo', veh='vh_hsr', vhmove='vm_fast', vview='vw_side', bg='b_paddy', sky='sk_blue', season='se_spr', light='l_soft', lens='z_200', motion='mo_pan', tone='o_nat', mood=['m_fresh'], avoid=['v_text'])),
  dict(id='pr_work_vehicle', c='work', name='働く車（建設現場）', s=dict(kind='kv', purpose='pu_recruit', ar='a169', style='s_photo', veh='vh_exc', vcol=['vc_yl'], vstate=['vs_mud'], vhmove='vm_unload', vview='vw_34', bg='b_constr', time='t_morn', light='l_hard', lens='z_35', tone='o_nat', mood=['m_energy'], real=['re_wear'], avoid=['v_text'])),
  dict(id='pr_deliv', c='work', name='宅配のバン（物流）', s=dict(kind='kv', purpose='pu_news', ar='a169', style='s_photo', veh='vh_deliv', vcol=['vc_wh'], vstate=['vs_wrap'], vhmove='vm_unload', vview='vw_34', bg='b_city', time='t_morn', light='l_soft', lens='z_35', tone='o_nat', mood=['m_clean'], avoid=['v_text'])),
  dict(id='pr_plane', c='thing', name='夕焼けの空港と旅客機', s=dict(kind='kv', purpose='pu_tour', ar='a219', style='s_cine', veh='vh_plane', vhmove='vm_take', vview='vw_low', bg='b_airport', sky='sk_sunset', time='t_gold', light='l_sunset', lens='z_200', tone='o_sunsetc', mood=['m_epic'])),
  dict(id='pr_ferry', c='thing', name='島へ向かうフェリー', s=dict(kind='kv', purpose='pu_tour', ar='a169', style='s_photo', veh='vh_ferry', vhmove='vm_wave', vview='vw_aerial', bg='b_ocean', weather='we_clear', light='l_hard', lens='z_24', tone='o_vivid', mood=['m_fresh'], avoid=['v_text'])),
  dict(id='pr_cycle', c='life', name='ロードバイクで峠道', s=dict(kind='kv', purpose='pu_post', ar='a45', style='s_photo', veh='vh_road', vhmove='vm_curve', vview='vw_34', bg='b_mount', season='se_aut', light='l_back', lens='z_200', tone='o_warm', mood=['m_energy'])),
  dict(id='pr_campervan', c='life', name='キャンピングカーの夜', s=dict(kind='kv', purpose='pu_wall', ar='a169', style='s_cine', veh='vh_camper', vstate=['vs_light'], vhmove='vm_park', vview='vw_34', bg='b_camp', sky='sk_stars', time='t_night', light='l_warm', lens='z_24', tone='o_cool', mood=['m_cozy', 'm_quiet'])),
  dict(id='pr_tall', c='create', name='嵐の海を進む帆船（油絵）', s=dict(kind='kv', purpose='pu_cover', ar='a23', style='s_oil', veh='vh_tall', vhmove='vm_wave', vview='vw_34', bg='b_ocean', weather='we_storm', light='l_drama', tone='o_low', mood=['m_epic', 'm_tense'], avoid=['v_text'])),
  # 動物・物・場所・空想・図解
  dict(id='pr_bird', c='thing', name='川辺のカワセミ', s=dict(kind='ka', purpose='pu_wall', ar='a32', style='s_photo', ani='an_kingfisher', apose='ap_sit', bg='b_lake', light='l_soft', lens='z_200', dof='d_f14', tone='o_nat', mood=['m_quiet'])),
  dict(id='pr_seaturtle', c='thing', name='海の中のウミガメ', s=dict(kind='ka', purpose='pu_wall', ar='a169', style='s_photo', ani='an_seaturtle', apose='ap_swim', bg='b_undersea', light='l_water', lens='z_24', tone='o_teal', mood=['m_calm'])),
  dict(id='pr_cosme', c='work', name='化粧品の商品写真', s=dict(kind='kobj', purpose='pu_ad', ar='a45', style='s_photo', shoot='sp_prod', otype='ob_cream', oplace='op_stand', obg='og_paper', odetail=['od_tex'], light='l_studio', lens='z_macro', dof='d_bokeh', tone='o_pastel', mood=['m_clean', 'm_lux'], avoid=['v_text'])),
  dict(id='pr_gadget', c='work', name='ガジェットの商品写真', s=dict(kind='kobj', purpose='pu_product', ar='a11', style='s_photo', shoot='sp_prod', otype='ob_earbuds', oplace='op_open', obg='og_conc', oshadow='os_soft', light='l_studio', lens='z_85', dof='d_f8', tone='o_cool', mood=['m_future', 'm_clean'], avoid=['v_text'])),
  dict(id='pr_sake', c='season', name='お歳暮の日本酒', s=dict(kind='kobj', purpose='pu_ad', ar='a45', style='s_photo', shoot='sp_prod', otype='ob_sakebottle', oplace='op_stand', obg='og_wood', oshadow='os_soft', season='se_win', light='l_win', lens='z_85', dof='d_bokeh', tone='o_jp', mood=['m_lux'], avoid=['v_text'])),
  dict(id='pr_estate', c='work', name='物件の写真（リビング）', s=dict(kind='karch', purpose='pu_estate', ar='a32', style='s_photo', shoot='sp_arch', btype='bt_living', istyle='is_nat', aview='av_whole', time='t_noon', light='l_win', lens='z_14', dof='d_deep', tone='o_high', mood=['m_bright', 'm_clean'], real=['re_scale'], avoid=['v_text'])),
  dict(id='pr_hotelroom', c='work', name='ホテルの客室', s=dict(kind='karch', purpose='pu_tour', ar='a32', style='s_photo', shoot='sp_arch', btype='bt_hotelroom', istyle='is_hotel', time='t_blue', light='l_warm', lens='z_24', dof='d_deep', tone='o_warm', mood=['m_lux', 'm_calm'], avoid=['v_text'])),
  dict(id='pr_canteen', c='work', name='明るい社員食堂（採用）', s=dict(kind='karch', purpose='pu_recruit', ar='a169', style='s_photo', shoot='sp_arch', btype='bt_canteen', istyle='is_nat', aview='av_busy', time='t_noon', light='l_win', lens='z_24', dof='d_deep', tone='o_high', mood=['m_bright'], avoid=['v_text'])),
  dict(id='pr_solar', c='work', name='太陽光発電所（空から）', s=dict(kind='karch', purpose='pu_report', ar='a169', style='s_photo', shoot='sp_aerial', btype='bt_solar', sky='sk_blue', time='t_noon', light='l_hard', lens='z_24', dof='d_deep', tone='o_vivid', mood=['m_future', 'm_clean'], avoid=['v_text'])),
  dict(id='pr_swim', c='work', name='業務フロー（担当ごと）', s=dict(kind='kdiag', purpose='pu_doc', ar='a169', style='s_flat', dtype='dt_swim', dcol='dc_2', dline='dl_thin', dtext='dx_none', mood=['m_clean']), f=dict(what='受注から出荷までの流れ（営業・倉庫・経理）')),
  dict(id='pr_safety', c='work', name='職場の安全ポスター', s=dict(kind='kdiag', purpose='pu_safety', ar='a23', style='s_flat', dtype='dt_caution', dcol='dc_full', dline='dl_thick', mood=['m_bright']), f=dict(what='足もとの段差に注意して歩く')),
  dict(id='pr_journey', c='work', name='カスタマージャーニー', s=dict(kind='kdiag', purpose='pu_slide', ar='a169', style='s_flat', dtype='dt_journey', dcol='dc_3', dline='dl_round', dtext='dx_none', mood=['m_clean']), f=dict(what='はじめて店に来たお客さまの体験')),
  dict(id='pr_exploded', c='work', name='製品の分解図', s=dict(kind='kdiag', purpose='pu_doc', ar='a43', style='s_iso', dtype='dt_exploded', dcol='dc_2', dline='dl_thin', dtext='dx_none', mood=['m_clean']), f=dict(what='ワイヤレスイヤホンの部品')),
  dict(id='pr_aurora', c='thing', name='オーロラの夜空', s=dict(kind='kland', purpose='pu_wall', ar='a916', style='s_photo', terrain='tr_aurora', time='t_night', light='l_moon', lens='z_14', motion='mo_long', tone='o_cool', mood=['m_myst', 'm_epic'])),
  dict(id='pr_tea', c='thing', name='朝の茶畑', s=dict(kind='kland', purpose='pu_tour', ar='a169', style='s_photo', terrain='tr_tea', season='se_esu', time='t_morn', weather='we_fog', light='l_soft', lens='z_85', tone='o_nat', mood=['m_fresh', 'm_quiet'], avoid=['v_text'])),
  dict(id='pr_pegasus', c='create', name='雲の上のペガサス', s=dict(kind='kcr', purpose='pu_cover', ar='a23', style='s_oil', crtype='cr_pegasus', crmood='cm_gentle', bg='b_clouds', time='t_gold', light='l_back', tone='o_warm', mood=['m_dreamy', 'm_epic'], avoid=['v_text'])),
  # 女性
  dict(id='pf_sales', c='work', name='女性の営業（商談）', s=dict(kind='kf', purpose='pu_recruit', ar='a169', style='s_photo', num='n2', rel='rl_client', age='g30', region='rg_jp', hlen='hl_m', harr='ha_low', job='jb_sales', expr='e_smile', pose='p_tabletshow', bg='b_meet', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_skin', 're_hand'], avoid=['v_text'])),
  dict(id='pf_concierge', c='work', name='ホテルのコンシェルジュ', s=dict(kind='kf', purpose='pu_tour', ar='a32', style='s_photo', num='n1', age='g30', hlen='hl_m', harr='ha_chig', job='jb_concierge', expr='e_welcome', pose='p_guide', bg='b_lounge', light='l_warm', shot='c_waist', lens='z_85', dof='d_bokeh', tone='o_warm', mood=['m_lux', 'm_pro'], real=['re_skin'])),
  dict(id='pf_patissier', c='work', name='パティシエの仕上げ', s=dict(kind='kf', purpose='pu_recruit', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_m', harr='ha_bun', job='jb_patissier', expr='e_focus', gaze='gz_hand', pose='p_cook', item=['i_cake'], bg='b_proktchn', light='l_soft', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_clean'], real=['re_hand'])),
  dict(id='pf_care', c='work', name='介護スタッフと利用者', s=dict(kind='kf', purpose='pu_clinic', ar='a32', style='s_photo', num='n2', rel='rl_carer', age='g30', region='rg_jp', job='jb_care', expr='e_kind', pose='p_wheel', bg='b_park', light='l_soft', shot='c_full', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_warm'], real=['re_skin', 're_cam'])),
  dict(id='pf_nailist', c='work', name='ネイリストの手元', s=dict(kind='kf', purpose='pu_nailc', ar='a45', style='s_photo', num='n1', age='g20b', job='jb_nailist', nail='nl_french', expr='e_focus', gaze='gz_hand', pose='p_check', bg='b_shop', light='l_soft', shot='c_close', lens='z_macro', dof='d_f14', tone='o_pastel', mood=['m_clean'], real=['re_hand'])),
  dict(id='pf_hair', c='work', name='ヘアカタログ（くびれヘア）', s=dict(kind='kf', purpose='pu_hairc', ar='a45', style='s_photo', shoot='sp_studio', num='n1', age='g20b', region='rg_jp', hlen='hl_m', hstyle=['hs_kubire'], hcol='hc_br', htex='tx_shine', expr='e_soft', facing='fc_34', pose='p_stand', bg='b_grad', light='l_studio', shot='c_bust', lens='z_85', dof='d_bokeh', tone='o_nat', mood=['m_fresh'], real=['re_hair', 're_skin'], avoid=['v_text'])),
  dict(id='pf_wine', c='life', name='ワインバーで乾杯', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n2', rel='rl_friend', age='g30', wtheme='wt_smart', expr='e_laugh', pose='p_cheers2', item=['i_wine'], bg='b_bar', time='t_night', light='l_candle', shot='c_waist', lens='z_50', dof='d_f14', tone='o_warm', mood=['m_cozy'], real=['re_cam'])),
  dict(id='pf_garden', c='life', name='家庭菜園の収穫', s=dict(kind='kf', purpose='pu_blog', ar='a45', style='s_photo', num='n1', age='g40', acc=['ac_straw'], wtheme='wt_natural', scene='sc_garden', expr='e_smile', pose='p_hold_dish', item=['i_basket'], bg='b_yard', season='se_sum', light='l_komore', shot='c_waist', lens='z_35', tone='o_nat', mood=['m_warm'], real=['re_life', 're_hand'])),
  dict(id='pf_senior', c='life', name='70代の女性の笑顔', s=dict(kind='kf', purpose='pu_news', ar='a45', style='s_photo', num='n1', age='g70', hlen='hl_s', hstyle=['hs_grayshort'], glasses='gl_round', wtheme='wt_natural', acc=['ac_stole'], expr='e_laugh', pose='p_sit', item=['i_teacup'], bg='b_home', light='l_win', shot='c_waist', lens='z_85', dof='d_bokeh', tone='o_warm', mood=['m_warm'], real=['re_skin', 're_glam'])),
  dict(id='pf_interview', c='work', name='面接（女性の面接官）', s=dict(kind='kf', purpose='pu_recruit', ar='a169', style='s_photo', num='n2', rel='rl_interview', age='g40', wtheme='wt_suit', expr='e_empathy', pose='p_talk', bg='b_meet', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_pro', 'm_calm'], real=['re_skin'], avoid=['v_text'])),
  # 男性
  dict(id='pm_itamae', c='work', name='板前の包丁さばき', s=dict(kind='km', purpose='pu_recruit', ar='a169', style='s_cine', num='n1', age='g50', job='jb_itamae', expr='e_focus', gaze='gz_hand', pose='p_cook', bg='b_proktchn', light='l_spot', shot='c_waist', lens='z_85', dof='d_bokeh', tone='o_low', mood=['m_pro', 'm_quiet'], real=['re_hand', 're_wear'])),
  dict(id='pm_architect', c='work', name='建築家と図面', s=dict(kind='km', purpose='pu_recruit', ar='a169', style='s_photo', num='n1', age='g40', glasses='gl_black', job='jb_architect', expr='e_think', pose='p_check', item=['i_blueprint'], bg='b_homeoffice', light='l_win', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_muted', mood=['m_pro'], real=['re_hand', 're_life'])),
  dict(id='pm_elec', c='work', name='電気工事士の点検', s=dict(kind='km', purpose='pu_recruit', ar='a32', style='s_photo', num='n1', age='g30', job='jb_elec', expr='e_focus', pose='p_inspect', item=['i_tool'], bg='b_factory', light='l_hard', shot='c_waist', lens='z_35', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_wear', 're_hand'])),
  dict(id='pm_driver', c='work', name='トラックの運転手', s=dict(kind='km', purpose='pu_recruit', ar='a169', style='s_photo', num='n1', age='g40', wtheme='wt_work', acc=['ac_cap'], expr='e_smile', pose='p_lean_car', bg='b_road', time='t_morn', light='l_back', shot='c_full', lens='z_35', tone='o_warm', mood=['m_fresh'], real=['re_wear'])),
  dict(id='pm_dj', c='create', name='DJ ブース', s=dict(kind='km', purpose='pu_event', ar='a45', style='s_photo', num='n1', age='g30', job='jb_dj', expr='e_cool', pose='p_stand', bg='b_live', time='t_night', light='l_gel', shot='c_waist', angle='v_low', lens='z_24', motion='mo_blur', tone='o_neon', mood=['m_energy'], real=['re_light'])),
  dict(id='pm_dad', c='life', name='休日の朝のコーヒー（男性）', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_film', num='n1', age='g40', beard='be_stub', wtheme='wt_room', expr='e_relax', pose='p_drink', item=['i_cup'], bg='b_window', time='t_morn', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_film', mood=['m_calm'], real=['re_life', 're_cam'])),
  dict(id='pm_carlean', c='life', name='愛車とオーナー', s=dict(kind='km', purpose='pu_post', ar='a169', style='s_cine', num='n1', age='g30', wtheme='wt_smart', outer='ot_leather', expr='e_conf', pose='p_lean_car', bg='b_road', time='t_gold', light='l_sunset', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_teal', mood=['m_cool'], real=['re_cam'])),
  dict(id='pm_senior', c='life', name='60代の男性の趣味（陶芸）', s=dict(kind='km', purpose='pu_news', ar='a32', style='s_photo', num='n1', age='g60', hlen='hl_s', hcol='hc_gr', job='jb_potter', scene='sc_pottery', expr='e_kind', gaze='gz_hand', pose='p_cook', bg='b_cabin', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_earth', mood=['m_quiet'], real=['re_hand', 're_wear'])),
  dict(id='pm_beekeeper', c='work', name='養蜂家と巣箱', s=dict(kind='km', purpose='pu_product', ar='a32', style='s_doc', num='n1', age='g40', job='jb_bee', expr='e_calm', pose='p_inspect', bg='b_farm', season='se_spr', light='l_soft', shot='c_waist', lens='z_50', tone='o_nat', mood=['m_warm'], real=['re_wear'])),
  dict(id='pm_sales', c='work', name='男性の営業（握手）', s=dict(kind='km', purpose='pu_web', ar='a169', style='s_photo', num='n2', rel='rl_client', age='g30', region='rg_jp', hlen='hl_s', hstyle=['hs_side'], job='jb_sales', expr='e_smile', pose='p_shake', bg='b_lobby', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_nat', mood=['m_pro'], real=['re_hand', 're_skin'], avoid=['v_text'])),
]
VID_PRESETS += [
  dict(id='vp_sizzle', c='thing', name='鉄板でじゅうじゅう（料理）', s=dict(kind='kfood', vpurpose='vu_ad', vstyle='vs_cm', fdish='fd_steak', mvfood=['mf_sizzle', 'mf_steam'], vshot='vh_ecu', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_macro', light='l_warm', tone='o_warm', vpace='vp_slowmo', vaudio=['vo_amb'], vamb=['va_kitchen'], vratio='vr_916', vlen='vd_6', vreal=['vr_phys'], vavoid=['vx_text'])),
  dict(id='vp_drink', c='thing', name='グラスに注がれる飲み物', s=dict(kind='kfood', vpurpose='vu_product', vstyle='vs_cm', fdish='fd_sodawater', mvfood=['mf_slow', 'mf_ice'], vshot='vh_ecu', vmove='vm_static', vlens='vl_macro', light='l_back', tone='o_cool', vpace='vp_slowmo', vaudio=['vo_amb'], vratio='vr_916', vlen='vd_6', vreal=['vr_phys'], vavoid=['vx_text'])),
  dict(id='vp_latte', c='life', name='ラテアートができるまで', s=dict(kind='kfood', vpurpose='vu_sns', vstyle='vs_cook', fdish='fd_latte', mvfood=['mf_latte'], vshot='vh_ecu', vangle='va_top', vmove='vm_static', light='l_win', tone='o_film', vaudio=['vo_amb'], vamb=['va_cafe'], vratio='vr_916', vlen='vd_8', vreal=['vr_phys', 'vr_hand'])),
  dict(id='vp_noodle', c='thing', name='麺を持ち上げる（ラーメン）', s=dict(kind='kfood', vpurpose='vu_ad', vstyle='vs_cm', fdish='fd_ramen', mvfood=['mf_lift', 'mf_steam'], vshot='vh_ecu', vmove='vm_dolly', vlens='vl_bokeh', light='l_warm', tone='o_warm', vpace='vp_slowmo', vaudio=['vo_amb'], vratio='vr_916', vlen='vd_6', vreal=['vr_phys'])),
  dict(id='vp_car', c='work', name='夜の街を走る電気自動車', s=dict(kind='kv', vpurpose='vu_ad', vstyle='vs_cm', veh='vh_ev', vcol=['vc_sv'], mvv=['mv_pass', 'mv_lights'], bg='b_city', time='t_night', vshot='vh_wide', vmove='vm_truck', vcamspd='vc_fast', light='l_neon', tone='o_teal', mood=['m_future'], vaudio=['vo_music'], vmusic='vu_elec', vratio='vr_169', vlen='vd_8', vreal=['vr_phys', 'vr_blur'], vavoid=['vx_text', 'vx_logo'])),
  dict(id='vp_plane', c='thing', name='夕焼けに離陸する旅客機', s=dict(kind='kv', vpurpose='vu_bg', vstyle='vs_cine', veh='vh_plane', mvv=['mv_take'], bg='b_airport', time='t_gold', vshot='vh_wide', vmove='vm_pan', vlens='vl_tele', light='l_sunset', tone='o_sunsetc', mood=['m_epic'], vaudio=['vo_amb'], vratio='vr_169', vlen='vd_10', vreal=['vr_phys'])),
  dict(id='vp_ferry', c='thing', name='港に着くフェリー（空撮）', s=dict(kind='kv', vpurpose='vu_intro', vstyle='vs_drone', veh='vh_ferry', mvv=['mv_dock'], bg='b_harbor', vshot='vh_wide', vmove='vm_drone', light='l_soft', tone='o_vivid', mood=['m_fresh'], vaudio=['vo_amb'], vamb=['va_wave'], vratio='vr_169', vlen='vd_10', vreal=['vr_phys'])),
  dict(id='vp_digger', c='work', name='働く車（ショベルカー）', s=dict(kind='kv', vpurpose='vu_intro', vstyle='vs_doc', veh='vh_exc', mvv=['mv_lift'], bg='b_constr', time='t_morn', vshot='vh_wide', vmove='vm_hand', light='l_hard', tone='o_nat', mood=['m_energy'], vaudio=['vo_amb'], vamb=['va_factory'], vratio='vr_169', vlen='vd_8', vreal=['vr_phys', 'vr_cam'])),
  dict(id='vf_concierge', c='work', name='ホテルのお出迎え（女性）', s=dict(kind='kf', vpurpose='vu_intro', vstyle='vs_cine', age='g30', job='jb_concierge', mvp=['mp_bow', 'mp_laugh'], bg='b_lounge', vshot='vh_med', vmove='vm_dolly', vcamspd='vc_slow', vlens='vl_bokeh', light='l_warm', tone='o_warm', mood=['m_lux'], vaudio=['vo_music'], vmusic='vu_piano', vratio='vr_169', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
  dict(id='vm_itamae', c='work', name='板前の仕事（男性）', s=dict(kind='km', vpurpose='vu_intro', vstyle='vs_doc', age='g50', job='jb_itamae', mvp=['mp_cook'], bg='b_proktchn', vshot='vh_med', vmove='vm_static', vlens='vl_bokeh', light='l_spot', tone='o_low', mood=['m_quiet'], vaudio=['vo_amb'], vamb=['va_kitchen'], vratio='vr_169', vlen='vd_8', vreal=['vr_hand', 'vr_phys'], vavoid=['vx_music'])),
]

# 乗り物や水辺のための場所
_ext('bg', [['b_paddy', '田園（田んぼ）', '田んぼの広がる田園', 'across green rice paddies in the countryside', 'rice paddies, countryside'],
  ['b_tracks', '線路沿い', '線路沿い', 'along railway tracks', 'railway tracks'], ['b_ocean', '大海原', '大海原', 'on the open ocean', 'open ocean'],
  ['b_harbor', '港', '港', 'at a harbor', 'harbor'], ['b_runway', '滑走路', '空港の滑走路', 'on an airport runway', 'runway'],
  ['b_highway', '高速道路', '高速道路', 'on a highway', 'highway'], ['b_racetrack', 'サーキット', 'サーキット', 'on a racetrack', 'racetrack'],
  ['b_showroom', 'ショールーム', '明るいショールーム', 'in a bright showroom', 'showroom']])
_order('bg', [('仕事', ['b_office', 'b_meet', 'b_class', 'b_cowork', 'b_homeoffice', 'b_lobby', 'b_factory', 'b_ware', 'b_constr', 'b_lab', 'b_server', 'b_shop', 'b_showroom', 'b_proktchn', 'b_hosp', 'b_farm', 'b_stage']),
  ('暮らし', ['b_home', 'b_kitchen', 'b_dining', 'b_bedroom', 'b_window', 'b_balcony', 'b_yard', 'b_cafe', 'b_kissa', 'b_lib', 'b_gym', 'b_night', 'b_cabin', 'b_conv']),
  ('街・おでかけ', ['b_city', 'b_harajuku', 'b_neon', 'b_alley', 'b_market', 'b_bridge', 'b_station', 'b_train', 'b_car', 'b_airport', 'b_plane', 'b_road', 'b_country', 'b_park', 'b_amuse', 'b_aqua', 'b_zoo', 'b_museum', 'b_cinema', 'b_live', 'b_show', 'b_arcade', 'b_karaoke', 'b_bar', 'b_lounge', 'b_roof']),
  ('乗り物の場所', ['b_highway', 'b_racetrack', 'b_tracks', 'b_paddy', 'b_runway', 'b_harbor', 'b_ocean']),
  ('スポーツ', ['b_stadium', 'b_gymfloor', 'b_court', 'b_golf', 'b_rink', 'b_dojo', 'b_dancest']),
  ('和・旅', ['b_shrine', 'b_temple', 'b_jcastle', 'b_garden', 'b_onsen', 'b_matsuri', 'b_hanabi', 'b_camp', 'b_ski', 'b_euro', 'b_nightmkt', 'b_chapel', 'b_mansion', 'b_ballroom']),
  ('海・水辺', ['b_resort', 'b_sea', 'b_beach', 'b_beachhouse', 'b_pool', 'b_nightpool', 'b_lake', 'b_waterfall', 'b_undersea']),
  ('自然', ['b_forest', 'b_jungle', 'b_sakura', 'b_momiji', 'b_fflower', 'b_mount', 'b_snow', 'b_desert']),
  ('空想・背景だけ', ['b_clouds', 'b_fantasy', 'b_castle', 'b_maglib', 'b_future', 'b_space', 'b_station2', 'b_dream', 'b_studio', 'b_plain', 'b_grad', 'b_bokeh'])])

# =====================================================================
# 第6版：水着・衣装を見つけやすく（並び・検索のことば・セットのタブ）、水着と衣装の種類を足す、
# 人気の顔立ち・髪型・ファッションの「パーツのセット」を足す
# =====================================================================
_ext('wtheme', [
  ['wt_sw_frill', 'フリルの水着', 'フリルのついたワンピースの水着', 'a one-piece swimsuit with frills', 'frilled swimsuit'],
  ['wt_sw_halter', 'ホルターネックの水着', 'ホルターネックの水着', 'a halter-neck swimsuit', 'halter neck swimsuit'],
  ['wt_sw_hw', 'ハイウエストのビキニ', 'ハイウエストのビキニ', 'a high-waisted bikini', 'high waisted bikini'],
  ['wt_sw_tankini', 'タンキニ', 'タンクトップ型の水着（タンキニ）', 'a tankini swimsuit', 'tankini'],
  ['wt_sw_offsh', 'オフショルダーの水着', 'オフショルダーのフリルの水着', 'an off-the-shoulder ruffled swimsuit', 'off shoulder swimsuit'],
  ['wt_sw_tee', '水着と T シャツ', '水着の上に大きめの T シャツ', 'a swimsuit with an oversized T-shirt over it', 'swimsuit, oversized t-shirt'],
  ['wt_sw_leg', 'スイムレギンス', 'ラッシュガードとスイムレギンス', 'a rash guard with swim leggings', 'swim leggings, rash guard'],
  ['wt_sw_shorts', '海パン（短め）', '短めの海パン（男性の水着）', 'short swim trunks (men’s swimwear)', 'swim trunks'],
  ['wt_bunny2', 'バニーの衣装（パンツスタイル）', 'バニーの衣装をパンツスタイルにしたもの（うさぎ耳、ベスト、蝶ネクタイ）', 'a pantsuit-style bunny costume with bunny ears, a vest and a bow tie', 'bunny costume, pantsuit style'],
  ['wt_maidmini', 'メイド服（ひざ丈）', 'メイド服（ひざ丈のワンピース、フリルのエプロン、ヘッドドレス）', 'a maid outfit with a knee-length dress, a frilled apron and a headdress', 'maid outfit, knee length'],
  ['wt_alice', 'エプロンドレス（童話風）', '青いワンピースと白いエプロンの童話風の服（ひざ下丈）', 'a fairy-tale style blue dress with a white apron, below the knee', 'fairy tale apron dress'],
  ['wt_waitress', 'レトロな喫茶店の制服', 'レトロな喫茶店の制服（ひざ下丈のワンピースとエプロン）', 'a retro diner waitress uniform with a below-the-knee dress and apron', 'retro waitress uniform'],
  ['wt_cafeuni', 'カフェの制服', '白いシャツと黒いエプロンのカフェの制服', 'a cafe uniform with a white shirt and a black apron', 'cafe uniform'],
  ['wt_santaf', 'サンタの衣装（ワンピース）', 'ひざ丈の赤いワンピースのサンタの衣装', 'a knee-length red Santa dress costume', 'santa dress'],
  ['wt_blackcat', '黒猫の仮装', 'ねこ耳と黒い服の黒猫の仮装', 'a black cat costume with cat ears and black clothes', 'black cat costume'],
  ['wt_racing', 'レースのキャンペーン衣装', 'モータースポーツのキャンペーンの衣装（ジャケットとパンツ）', 'a motorsport promotional team outfit with a jacket and trousers', 'motorsport team outfit'],
  ['wt_dancecos', 'ダンスの衣装（きらめき）', 'きらめく生地のダンスの衣装（ひざ丈）', 'a sparkling dance costume, knee-length', 'sparkly dance costume'],
  ['wt_band', 'バンドのステージ衣装', 'バンドのステージ衣装（レザーと黒）', 'a band stage outfit in leather and black', 'band stage outfit'],
])
_fo('wtheme', ['wt_sw_frill', 'wt_sw_halter', 'wt_sw_hw', 'wt_sw_tankini', 'wt_sw_offsh', 'wt_maidmini', 'wt_alice', 'wt_waitress', 'wt_santaf'])
_mo('wtheme', ['wt_sw_shorts'])
_order('wtheme', [('仕事', ['wt_suit', 'wt_bc', 'wt_office', 'wt_work']),
  ('ふだん', ['wt_casual', 'wt_smart', 'wt_fem', 'wt_natural', 'wt_trad', 'wt_amekaji', 'wt_used', 'wt_minimal', 'wt_room', 'wt_pajama']),
  ('水着・ビーチ', ['wt_sw_one', 'wt_sw_bikini', 'wt_sw_hw', 'wt_sw_halter', 'wt_sw_frill', 'wt_sw_offsh', 'wt_sw_tankini', 'wt_sw_pareo', 'wt_sw_cover', 'wt_sw_tee', 'wt_sw_rash', 'wt_sw_leg', 'wt_sw_trunks', 'wt_sw_shorts', 'wt_sw_comp', 'wt_sw_wet']),
  ('ステージ・衣装', ['wt_bunny', 'wt_bunny2', 'wt_maid', 'wt_maidmini', 'wt_cheer', 'wt_cheerm', 'wt_idol', 'wt_kpop', 'wt_stage', 'wt_dancecos', 'wt_band', 'wt_butler', 'wt_alice', 'wt_waitress', 'wt_cafeuni', 'wt_racing', 'wt_magician', 'wt_pirate', 'wt_cowboy', 'wt_prince', 'wt_princess', 'wt_detective', 'wt_onesie']),
  ('ファッションの系統', ['wt_street', 'wt_sportmix', 'wt_tech', 'wt_mode', 'wt_boho', 'wt_vintage', 'wt_punk', 'wt_gothic', 'wt_artist', 'wt_jirai', 'wt_jiraim', 'wt_ryosan', 'wt_gal', 'wt_harajuku', 'wt_korean', 'wt_y2k', 'wt_cityboy', 'wt_visual', 'wt_hiphop', 'wt_skate', 'wt_ivy', 'wt_mori', 'wt_classic', 'wt_marine', 'wt_rock', 'wt_genderless']),
  ('おでかけ・式', ['wt_outdoor', 'wt_resort', 'wt_formal', 'wt_guest', 'wt_wdress', 'wt_tux']),
  ('スポーツ', ['wt_sport', 'wt_sp_tennis', 'wt_sp_golf', 'wt_sp_base', 'wt_sp_soccer', 'wt_sp_basket', 'wt_sp_run', 'wt_sp_cycle', 'wt_sp_ski', 'wt_sp_climb', 'wt_sp_dance', 'wt_sp_ballet', 'wt_sp_figure', 'wt_sp_judo', 'wt_sp_karate', 'wt_sp_kendo', 'wt_sp_kyudo', 'wt_sp_box', 'wt_sp_horse', 'wt_sp_race']),
  ('和装・時代', ['wt_kimono', 'wt_furisode', 'wt_yukata', 'wt_hakama', 'wt_jinbei', 'wt_happi', 'wt_miko', 'wt_ryuso', 'wt_wamod', 'wt_taisho', 'wt_showa', 'wt_edo', 'wt_victoria']),
  ('世界の民族衣装', ['wt_hanbok', 'wt_china', 'wt_aodai', 'wt_sari', 'wt_dirndl', 'wt_kilt', 'wt_flamenco', 'wt_muumuu']),
  ('行事・空想', ['wt_halloween', 'wt_vampire', 'wt_blackcat', 'wt_angel', 'wt_santa', 'wt_santaf', 'wt_fantasy', 'wt_sf', 'wt_steam', 'wt_ninja', 'wt_samurai', 'wt_hero'])])
IMG_CARE += ['wt_sw_frill', 'wt_sw_halter', 'wt_sw_hw', 'wt_sw_tankini', 'wt_sw_offsh', 'wt_sw_tee', 'wt_sw_leg', 'wt_sw_shorts', 'wt_bunny2', 'wt_maidmini', 'wt_dancecos']
_ext('acc', [['ac_hearing', '補聴器', '耳にかけた補聴器', 'a behind-the-ear hearing aid', 'hearing aid'], ['ac_hijab', 'ヘッドスカーフ（ヒジャブ）', '髪をおおうヘッドスカーフ（ヒジャブ）', 'a hijab headscarf', 'hijab']])
_ext('item', [['i_cane', '白杖', '白杖', 'a white cane', 'white cane'], ['i_cocktail', 'カクテルグラス', 'カクテルグラス', 'a cocktail glass', 'cocktail glass'], ['i_fanmini', 'うちわ（応援用）', '応援用のうちわ', 'a fan-made cheering hand fan', 'cheering fan']])

# セットのタブ「コスチューム・水着」に入る服（水着・ビーチ と ステージ・衣装 の小見出しのもの）
def _div_ids(k, labs):
    g = _G[k]; cur = ''; out = []
    for o in g['opts']:
        if o[0] in g['div']: cur = g['div'][o[0]]
        if cur in labs: out.append(o[0])
    return out
IMG_COS = _div_ids('wtheme', ['水着・ビーチ', 'ステージ・衣装'])

# さがすときのことば（ラベルに無い言い方でも見つかるように）
IMG_ALIAS = {
  'wt_bunny': 'バニーガール バニー うさぎ', 'wt_bunny2': 'バニーガール バニー うさぎ', 'wt_maid': 'メイドさん メイドカフェ', 'wt_maidmini': 'メイドさん メイドカフェ',
  'wt_cheer': 'チアガール チア 応援', 'wt_cheerm': 'チアガール チア 応援', 'wt_idol': 'アイドル衣装', 'wt_china': 'チャイナ服 チャイナ',
  'wt_sw_one': '水着 スイムウェア 海 プール', 'wt_sw_bikini': '水着 スイムウェア 海 プール', 'wt_sw_hw': '水着 ビキニ', 'wt_sw_halter': '水着', 'wt_sw_frill': '水着',
  'wt_sw_offsh': '水着', 'wt_sw_tankini': '水着', 'wt_sw_pareo': '水着 ビーチ', 'wt_sw_cover': '水着 ラッシュ', 'wt_sw_tee': '水着', 'wt_sw_rash': '水着 ラッシュ',
  'wt_sw_leg': '水着', 'wt_sw_trunks': '水着 海パン', 'wt_sw_shorts': '水着 サーフパンツ', 'wt_sw_comp': '水着 スクール 水泳', 'wt_sw_wet': 'サーフィン ダイビング',
  'wt_wdress': 'ウェディングドレス 花嫁 結婚式', 'wt_tux': '新郎 結婚式', 'wt_office': 'OL オフィスカジュアル', 'wt_suit': 'スーツ ビジネス リクルート',
  'wt_jirai': 'じらい 地雷', 'wt_gal': 'ギャル', 'wt_onesie': '着ぐるみ パジャマ', 'wt_kimono': 'きもの 和服', 'wt_yukata': 'ゆかた 夏祭り',
  'jb_nurse': 'ナース', 'jb_ca': 'CA キャビンアテンダント', 'jb_doctor': 'ドクター 医者', 'jb_chef': 'シェフ コック', 'jb_recept': '受付嬢', 'jb_hair': '美容師 ヘアメイク',
  'jb_eng': 'エンジニア プログラマー SE', 'jb_teacher': '先生 講師', 'jb_pilot': 'パイロット', 'jb_police': '', 'jb_fire': '消防士',
  'vh_hsr': '新幹線 しんかんせん', 'vh_kei': '軽自動車 軽トラ', 'vh_exc': 'ショベルカー パワーショベル', 'vh_amb': '救急車', 'vh_fire': '消防車',
}
IMG_ALIAS = {k: v for k, v in IMG_ALIAS.items() if v}

# 人気のパーツのセット（その段の項目だけにまとめて入る。g='f' は女性、'm' は男性、'' はどちらも）
IMG_PARTSETS = [
  # 顔立ち（女性）
  dict(id='fz_tanuki', step='face', g='f', name='たぬき顔（やわらかくかわいい）', s=dict(fshape='fs_round', eye='ey_round', brow='br_nat', nose='ns_small', lips='lp_up', makeup=['mk_cheek', 'mk_coral'])),
  dict(id='fz_kitsune', step='face', g='f', name='きつね顔（すっきりクール）', s=dict(fshape='fs_oval', eye='ey_up', brow='br_thin', nose='ns_high', lips='lp_thin', makeup=['mk_line', 'mk_brown'])),
  dict(id='fz_neko', step='face', g='f', name='ねこ顔（小顔でつり目）', s=dict(fshape='fs_heart', eye='ey_up', brow='br_arch', nose='ns_small', lips='lp_small', makeup=['mk_line', 'mk_pinkt'])),
  dict(id='fz_usagi', step='face', g='f', name='うさぎ顔（丸い目でやさしい）', s=dict(fshape='fs_round', eye='ey_big', brow='br_arch', nose='ns_round', lips='lp_small', makeup=['mk_pinkt', 'mk_cheek'])),
  dict(id='fz_korean', step='face', g='f', name='韓国風（ツヤ肌とまっすぐ眉）', s=dict(fshape='fs_oval', eye='ey_hood', brow='br_str', nose='ns_high', lips='lp_full', makeup=['mk_dewy', 'mk_gloss', 'mk_coral'], skin=['sk_glow'])),
  dict(id='fz_natural', step='face', g='f', name='ナチュラル美人', s=dict(fshape='fs_oval', eye='ey_almond', brow='br_nat', nose='ns_high', lips='lp_up', makeup=['mk_nat'], skin=['sk_pore'])),
  dict(id='fz_mature', step='face', g='f', name='大人っぽく上品', s=dict(fshape='fs_long', eye='ey_almond', brow='br_arch', nose='ns_high', lips='lp_thin', makeup=['mk_brown', 'mk_nude', 'mk_mattebase'])),
  dict(id='fz_coolbeauty', step='face', g='f', name='クールビューティー', s=dict(fshape='fs_dia', eye='ey_up', brow='br_bold', nose='ns_high', lips='lp_full', makeup=['mk_line', 'mk_red'], fmark=['fm_cheek'])),
  dict(id='fz_wafu', step='face', g='f', name='和風美人', s=dict(fshape='fs_oval', eye='ey_mono', brow='br_thin', nose='ns_small', lips='lp_small', skint='st_fair', makeup=['mk_wa'])),
  dict(id='fz_healthy', step='face', g='f', name='健康的（日焼け肌）', s=dict(fshape='fs_oval', eye='ey_big', brow='br_str', skint='st_tan', lips='lp_wide', makeup=['mk_orange'], skin=['sk_tan'], fmark=['fm_freck'])),
  dict(id='fz_galf', step='face', g='f', name='ギャル風（はっきりメイク）', s=dict(fshape='fs_heart', eye='ey_dbl', brow='br_arch', lips='lp_full', makeup=['mk_bold', 'mk_shine', 'mk_line', 'mk_gloss'])),
  dict(id='fz_cutef', step='face', g='f', name='笑顔がかわいい（えくぼ）', s=dict(fshape='fs_round', eye='ey_down', brow='br_nat', lips='lp_up', fmark=['fm_dimple'], makeup=['mk_light', 'mk_cheek'])),
  # 顔立ち（男性）
  dict(id='fz_shio', step='face', g='m', name='塩顔（あっさり）', s=dict(fshape='fs_oval', eye='ey_mono', brow='br_nat', nose='ns_small', lips='lp_thin', beard='be_none')),
  dict(id='fz_shoyu', step='face', g='m', name='しょうゆ顔（すっきり和風）', s=dict(fshape='fs_long', eye='ey_hood', brow='br_str', nose='ns_high', lips='lp_thin', beard='be_none')),
  dict(id='fz_sauce', step='face', g='m', name='ソース顔（ほりが深い）', s=dict(fshape='fs_square', eye='ey_dbl', brow='br_bold', nose='ns_high', lips='lp_full', fmark=['fm_jaw'])),
  dict(id='fz_sawayaka', step='face', g='m', name='さわやか', s=dict(fshape='fs_oval', eye='ey_almond', brow='br_str', nose='ns_high', lips='lp_up', beard='be_none', skin=['sk_matte'])),
  dict(id='fz_kpopm', step='face', g='m', name='韓国風（つるんとした肌）', s=dict(fshape='fs_heart', eye='ey_hood', brow='br_str', nose='ns_high', lips='lp_full', beard='be_none', skin=['sk_glow'])),
  dict(id='fz_wild', step='face', g='m', name='ワイルド', s=dict(fshape='fs_square', eye='ey_almond', brow='br_bold', nose='ns_wide', beard='be_stub', skint='st_tan', fmark=['fm_jaw'])),
  dict(id='fz_gentle', step='face', g='m', name='やさしい（たれ目）', s=dict(fshape='fs_round', eye='ey_down', brow='br_arch', nose='ns_round', lips='lp_up', fmark=['fm_line'])),
  dict(id='fz_intel', step='face', g='m', name='知的（めがね）', s=dict(fshape='fs_long', eye='ey_almond', brow='br_nat', nose='ns_high', glasses='gl_thin', beard='be_none')),
  dict(id='fz_dandy', step='face', g='m', name='ダンディ（大人）', s=dict(fshape='fs_square', eye='ey_almond', brow='br_bold', nose='ns_aqui', beard='be_short', skin=['sk_age'], fmark=['fm_line'])),
  dict(id='fz_silver', step='face', g='', name='年齢を重ねた魅力（笑いじわ）', s=dict(fshape='fs_oval', eye='ey_down', brow='br_nat', fmark=['fm_line'], skin=['sk_age', 'sk_real'])),
  # 髪型
  dict(id='hz_kbob', step='hair', g='f', name='切りっぱなしボブ', s=dict(hlen='hl_bob', hstyle=['hs_tassel'], bang='bg_see', htex='tx_silk', hcol='hc_dbr')),
  dict(id='hz_klong', step='hair', g='f', name='韓国風のゆる巻きロング', s=dict(hlen='hl_l', hstyle=['hs_yoshin'], bang='bg_side', htex='tx_soft', hcol='hc_br')),
  dict(id='hz_kubire', step='hair', g='f', name='くびれミディアム', s=dict(hlen='hl_m', hstyle=['hs_kubire'], bang='bg_see', htex='tx_shine', hcol='hc_br')),
  dict(id='hz_wolff', step='hair', g='f', name='ウルフカット', s=dict(hlen='hl_m', hstyle=['hs_wolf'], bang='bg_short', htex='tx_matte', hcol='hc_ash')),
  dict(id='hz_hime', step='hair', g='f', name='姫カットの黒髪ロング', s=dict(hlen='hl_vl', hstyle=['hs_hime'], bang='bg_full', htex='tx_silk', hcol='hc_bk')),
  dict(id='hz_ponyf', step='hair', g='f', name='高めのポニーテール', s=dict(hlen='hl_l', harr='ha_pony', bang='bg_see', htex='tx_shine', hacc=['hk_scr'])),
  dict(id='hz_bunf', step='hair', g='f', name='ゆるいお団子', s=dict(hlen='hl_m', harr='ha_bun', bang='bg_side', htex='tx_soft')),
  dict(id='hz_pixie', step='hair', g='f', name='ハンサムショート', s=dict(hlen='hl_s', hstyle=['hs_handsome'], bang='bg_side', htex='tx_matte', hcol='hc_bk')),
  dict(id='hz_mash', step='hair', g='m', name='マッシュ', s=dict(hlen='hl_s', hstyle=['hs_mash'], bang='bg_long', htex='tx_soft', hcol='hc_dbr')),
  dict(id='hz_centerm', step='hair', g='m', name='センターパート', s=dict(hlen='hl_m', hstyle=['hs_center'], bang='bg_cen', htex='tx_silk', hcol='hc_bk')),
  dict(id='hz_twoblock', step='hair', g='m', name='ツーブロックのさっぱりショート', s=dict(hlen='hl_s', hstyle=['hs_two'], bang='bg_short', htex='tx_matte', hcol='hc_bk')),
  dict(id='hz_perm', step='hair', g='m', name='ゆるいパーマ', s=dict(hlen='hl_m', hstyle=['hs_perm'], bang='bg_long', htex='tx_soft', hcol='hc_br')),
  dict(id='hz_back', step='hair', g='m', name='オールバック', s=dict(hlen='hl_s', hstyle=['hs_back'], bang='bg_back', htex='tx_shine', hcol='hc_bk')),
  dict(id='hz_wolfm', step='hair', g='m', name='ウルフ（メンズ）', s=dict(hlen='hl_m', hstyle=['hs_wolf'], bang='bg_short', htex='tx_matte', hcol='hc_ash')),
  dict(id='hz_buzz', step='hair', g='m', name='短い刈り上げ', s=dict(hlen='hl_buzz', htex='tx_matte', hcol='hc_bk')),
  dict(id='hz_gray', step='hair', g='', name='グレイヘアのショート', s=dict(hlen='hl_s', hstyle=['hs_grayshort'], htex='tx_silk', hcol='hc_gr')),
  # ファッション（女性）
  dict(id='fw_korean', step='wear', g='f', name='韓国風きれいめ', s=dict(wtheme='wt_korean', top=['tp_knit'], bottom='bt_wide', shoes='sh_loafer', wcol=['wc_cr', 'wc_bg'], acc=['ac_shoulder', 'ac_ear'])),
  dict(id='fw_otona', step='wear', g='f', name='大人カジュアル（トレンチ）', s=dict(wtheme='wt_smart', top=['tp_blouse'], outer='ot_trench', bottom='bt_tuck', shoes='sh_loafer', wcol=['wc_bg', 'wc_wh'], acc=['ac_watch'])),
  dict(id='fw_office', step='wear', g='f', name='オフィスカジュアル', s=dict(wtheme='wt_office', top=['tp_bow'], outer='ot_nocollar', bottom='bt_tight', shoes='sh_pumps', wcol=['wc_nv', 'wc_wh'], acc=['ac_watch', 'ac_pearl'])),
  dict(id='fw_french', step='wear', g='f', name='フレンチカジュアル', s=dict(wtheme='wt_marine', top=['tp_border'], bottom='bt_jeans', shoes='sh_ballet', acc=['ac_beret', 'ac_basket'], wcol=['wc_nv', 'wc_wh'])),
  dict(id='fw_y2k', step='wear', g='f', name='Y2K', s=dict(wtheme='wt_y2k', top=['tp_graphic'], bottom='bt_cargo', shoes='sh_platform', acc=['ac_sunglass', 'ac_pochette'], wcol=['wc_pk', 'wc_bl'])),
  dict(id='fw_jirai', step='wear', g='f', name='地雷系', s=dict(wtheme='wt_jirai', legw='lw_lace', shoes='sh_platform', acc=['ac_choker', 'ac_heartbag'], wcol=['wc_bk', 'wc_pk'])),
  dict(id='fw_ryosan', step='wear', g='f', name='量産型', s=dict(wtheme='wt_ryosan', legw='lw_lace', shoes='sh_strap', acc=['ac_heartbag'], wcol=['wc_pk', 'wc_wh'])),
  dict(id='fw_streetf', step='wear', g='f', name='ストリート', s=dict(wtheme='wt_street', top=['tp_hood'], bottom='bt_cargo', shoes='sh_dad', acc=['ac_cap'], fit=['fi_over'], wcol=['wc_bk', 'wc_kh'])),
  dict(id='fw_athleisure', step='wear', g='f', name='アスレジャー', s=dict(wtheme='wt_sportmix', top=['tp_zip'], legw='lw_leg', shoes='sh_sneak', acc=['ac_swatch', 'ac_ruck'], wcol=['wc_gy', 'wc_bk'])),
  dict(id='fw_pale', step='wear', g='f', name='淡い色のきれいめ', s=dict(wtheme='wt_minimal', top=['tp_knit'], bottom='bt_pleat', shoes='sh_flats', wcol=['wc_cr', 'wc_wh'], wmat=['wm_wool'])),
  dict(id='fw_resortf', step='wear', g='f', name='リゾート（ワンピース）', s=dict(wtheme='wt_resort', dress='dr_maxi', shoes='sh_sandal', acc=['ac_straw', 'ac_basket'], wmat=['wm_linen'], wcol=['wc_wh'])),
  dict(id='fw_winterf', step='wear', g='f', name='冬のきれいめ（ロングコート）', s=dict(wtheme='wt_smart', top=['tp_turtle'], outer='ot_chester', bottom='bt_long', shoes='sh_long', acc=['ac_scarf'], wcol=['wc_gy', 'wc_bk'])),
  dict(id='fw_classicf', step='wear', g='f', name='クラシカル（フリルとレース）', s=dict(wtheme='wt_classic', legw='lw_lace', shoes='sh_strap', acc=['ac_brooch'], wcol=['wc_cr', 'wc_br'])),
  dict(id='fw_bikini', step='wear', g='f', name='ビーチ（ビキニ）', s=dict(wtheme='wt_sw_bikini', shoes='sh_beach', acc=['ac_straw', 'ac_sunglass'])),
  dict(id='fw_swimone', step='wear', g='f', name='プール（ワンピースの水着）', s=dict(wtheme='wt_sw_one', shoes='sh_beach', acc=['ac_sunglass'])),
  dict(id='fw_bunny', step='wear', g='f', name='バニーの衣装', s=dict(wtheme='wt_bunny')),
  dict(id='fw_maid', step='wear', g='f', name='メイド服', s=dict(wtheme='wt_maid', legw='lw_tights', shoes='sh_strap')),
  dict(id='fw_cheer', step='wear', g='f', name='チアリーダー', s=dict(wtheme='wt_cheer', shoes='sh_sneak', legw='lw_crew')),
  dict(id='fw_yukataf', step='wear', g='f', name='浴衣（夏祭り）', s=dict(wtheme='wt_yukata', shoes='sh_geta', acc=['ac_basket'])),
  # ファッション（男性）
  dict(id='fm_cityboy', step='wear', g='m', name='シティボーイ', s=dict(wtheme='wt_cityboy', top=['tp_shirt'], bottom='bt_wide', shoes='sh_sneak', acc=['ac_tote', 'ac_bucket'], fit=['fi_over'], wcol=['wc_nv', 'wc_wh'])),
  dict(id='fm_kirei', step='wear', g='m', name='きれいめ（ジャケパン）', s=dict(wtheme='wt_smart', top=['tp_tee'], outer='ot_jacket', bottom='bt_slacks', shoes='sh_leather', wcol=['wc_nv', 'wc_wh'], acc=['ac_watch'])),
  dict(id='fm_korean', step='wear', g='m', name='韓国風', s=dict(wtheme='wt_korean', top=['tp_knit'], bottom='bt_slacks', shoes='sh_loafer', wcol=['wc_bk', 'wc_gy'], acc=['ac_neck'])),
  dict(id='fm_street', step='wear', g='m', name='ストリート', s=dict(wtheme='wt_street', top=['tp_hood'], bottom='bt_cargo', shoes='sh_dad', acc=['ac_cap'], fit=['fi_over'], wcol=['wc_bk'])),
  dict(id='fm_amekaji', step='wear', g='m', name='アメカジ', s=dict(wtheme='wt_amekaji', top=['tp_flannel'], bottom='bt_jeans', shoes='sh_work', acc=['ac_belt'], wmat=['wm_denim'])),
  dict(id='fm_outdoor', step='wear', g='m', name='アウトドアミックス', s=dict(wtheme='wt_outdoor', outer='ot_mount', bottom='bt_cargo', shoes='sh_hike', acc=['ac_ruck', 'ac_bucket'])),
  dict(id='fm_suit', step='wear', g='m', name='ビジネス（スーツ）', s=dict(wtheme='wt_suit', acc=['ac_tie', 'ac_watch'], shoes='sh_leather', wcol=['wc_nv'], fit=['fi_neat'])),
  dict(id='fm_bizcas', step='wear', g='m', name='ビジネスカジュアル', s=dict(wtheme='wt_office', top=['tp_ox'], outer='ot_jacket', bottom='bt_chino', shoes='sh_loafer', wcol=['wc_nv', 'wc_bg'])),
  dict(id='fm_mode', step='wear', g='m', name='モード（黒）', s=dict(wtheme='wt_mode', top=['tp_mock'], outer='ot_soutien', bottom='bt_wide', shoes='sh_chelsea', wcol=['wc_bk'])),
  dict(id='fm_ivy', step='wear', g='m', name='アイビー', s=dict(wtheme='wt_ivy', top=['tp_ox', 'tp_kvest'], bottom='bt_chino', shoes='sh_loafer', wcol=['wc_nv', 'wc_bg'])),
  dict(id='fm_winterm', step='wear', g='m', name='冬（チェスターコート）', s=dict(wtheme='wt_smart', top=['tp_turtle'], outer='ot_chester', bottom='bt_slacks', shoes='sh_chelsea', acc=['ac_scarf'], wcol=['wc_gy', 'wc_bk'])),
  dict(id='fm_beach', step='wear', g='m', name='夏の海（サーフパンツ）', s=dict(wtheme='wt_sw_trunks', top=['tp_aloha'], shoes='sh_beach', acc=['ac_sunglass'], fit=['fi_open'])),
  dict(id='fm_jinbei', step='wear', g='m', name='甚平（夏祭り）', s=dict(wtheme='wt_jinbei', shoes='sh_setta')),
  dict(id='fm_jiraim', step='wear', g='m', name='地雷系（メンズ）', s=dict(wtheme='wt_jiraim', acc=['ac_blackmask', 'ac_neck'], shoes='sh_platform', wcol=['wc_bk'])),
]

# 前の版のセットの小物を直す
for _p in IMG_PRESETS:
    if _p['id'] == 'pm_jirai': _p['s']['acc'] = ['ac_blackmask', 'ac_neck']

IMG_PRESETS += [
  dict(id='pf_bikini', c='season', name='プールサイドのビキニ', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_l', hstyle=['hs_wave'], wtheme='wt_sw_bikini', acc=['ac_sunglass'], shoes='sh_beach', scene='sc_pool', expr='e_laugh', pose='p_sit', bg='b_pool', season='se_sum', time='t_after', light='l_soft', shot='c_full', lens='z_50', tone='o_nat', mood=['m_summer'], real=['re_skin', 're_cam'])),
  dict(id='pf_resortbikini', c='season', name='南国のビーチ（ハイウエストのビキニ）', s=dict(kind='kf', purpose='pu_tour', ar='a169', style='s_photo', num='n1', age='g20b', hlen='hl_l', wtheme='wt_sw_hw', acc=['ac_straw'], expr='e_smile', pose='p_walk', bg='b_resort', season='se_sum', time='t_gold', light='l_back', shot='c_full', lens='z_85', dof='d_bokeh', tone='o_warm', mood=['m_summer', 'm_fresh'], real=['re_cam'])),
  dict(id='pf_frillswim', c='season', name='フリルの水着と浮き輪（イラスト）', s=dict(kind='kf', purpose='pu_illust', ar='a34', style='s_anime', num='n1', age='g20a', prop='pr7', hlen='hl_l', harr='ha_pony', wtheme='wt_sw_frill', item=['i_float'], expr='e_genki', pose='p_splash', bg='b_beach', season='se_sum', light='l_hard', tone='o_vivid', mood=['m_summer'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pf_bunnyanime', c='create', name='バニーの衣装（アニメ風）', s=dict(kind='kf', purpose='pu_illust', ar='a23', style='s_anime', num='n1', age='g20b', prop='pr7', hlen='hl_l', hstyle=['hs_wave'], hcol='hc_sv', wtheme='wt_bunny', expr='e_wink', pose='p_kime', bg='b_show', light='l_spot', tone='o_gold', mood=['m_lux'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pf_maidcafe', c='create', name='メイドカフェ風のおもてなし', s=dict(kind='kf', purpose='pu_illust', ar='a34', style='s_anime', num='n1', age='g20a', prop='pr7', hlen='hl_l', harr='ha_half', hacc=['hk_headdress'], wtheme='wt_maidmini', item=['i_tray'], scene='sc_conceptcafe', expr='e_genki', pose='p_hheart', bg='b_kissa', light='l_warm', tone='o_pastel', mood=['m_cute'], qual=['q_line'], avoid=['v_text'])),
  dict(id='pf_swimmer', c='life', name='競泳の選手', s=dict(kind='kf', purpose='pu_ad', ar='a169', style='s_photo', shoot='sp_sport', num='n1', age='g20b', build='bd_ath', wtheme='wt_sw_comp', acc=['ac_goggles'], scene='sc_swim', expr='e_determined', pose='p_swim', bg='b_pool', light='l_hard', shot='c_waist', lens='z_200', motion='mo_freeze', tone='o_cool', mood=['m_energy'], real=['re_cam'])),
  dict(id='pf_santa', c='season', name='サンタの衣装でプレゼント', s=dict(kind='kf', purpose='pu_xmas', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_l', wtheme='wt_santaf', acc=['ac_santa'], item=['i_gift'], expr='e_smile', pose='p_hold2', bg='b_home', event='ev_xmas', light='l_illumi', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_festive'])),
  dict(id='pf_waitress', c='create', name='レトロな喫茶店の店員', s=dict(kind='kf', purpose='pu_illust', ar='a23', style='s_film', num='n1', age='g20b', hlen='hl_m', harr='ha_pony', wtheme='wt_waitress', item=['i_tray'], expr='e_smile', pose='p_serve', bg='b_kissa', era='er_showa', light='l_win', shot='c_knee', lens='z_50', tone='o_film', mood=['m_retro'])),
  dict(id='pm_trunks', c='season', name='夏の海辺（サーフパンツ）', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', build='bd_toned', skint='st_tan', wtheme='wt_sw_trunks', acc=['ac_sunglass'], item=['i_surf'], expr='e_laugh', pose='p_walk', bg='b_beach', season='se_sum', time='t_after', light='l_back', shot='c_full', lens='z_50', tone='o_warm', mood=['m_summer'], real=['re_cam'])),
  dict(id='pm_swimmer', c='life', name='競泳の選手（男性）', s=dict(kind='km', purpose='pu_ad', ar='a169', style='s_photo', shoot='sp_sport', num='n1', age='g20b', build='bd_ath', wtheme='wt_sw_comp', acc=['ac_goggles'], scene='sc_swim', expr='e_determined', pose='p_swim', bg='b_pool', light='l_hard', shot='c_waist', lens='z_200', motion='mo_freeze', tone='o_cool', mood=['m_energy'], real=['re_cam'])),
  dict(id='pm_bunny2', c='create', name='バニーの衣装（パンツスタイル・男性）', s=dict(kind='km', purpose='pu_cosref', ar='a23', style='s_photo', shoot='sp_studio', num='n1', age='g20b', hlen='hl_m', hstyle=['hs_center'], wtheme='wt_bunny2', expr='e_cool', pose='p_kime', bg='b_show', light='l_spot', shot='c_knee', lens='z_85', dof='d_bokeh', tone='o_moody', mood=['m_cool'], avoid=['v_text'])),
  dict(id='pm_cafeuni', c='work', name='カフェの店員（男性）', s=dict(kind='km', purpose='pu_recruit', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_s', hstyle=['hs_mash'], wtheme='wt_cafeuni', expr='e_welcome', pose='p_serve', bg='b_cafe', light='l_win', shot='c_waist', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_cozy'], real=['re_skin'])),
]
VID_PRESETS += [
  dict(id='vf_bikini', c='season', name='プールで水しぶき（ビキニ）', s=dict(kind='kf', vpurpose='vu_sns', vstyle='vs_cine', age='g20b', hlen='hl_l', wtheme='wt_sw_bikini', mvp=['mp_splash', 'mp_laugh'], bg='b_pool', season='se_sum', time='t_after', vshot='vh_med', vmove='vm_static', light='l_hard', tone='o_vivid', mood=['m_summer'], vpace='vp_slowmo', vaudio=['vo_amb', 'vo_music'], vamb=['va_pool'], vmusic='vu_tropical', vratio='vr_916', vlen='vd_6', vreal=['vr_phys', 'vr_same'])),
  dict(id='vf_bunny', c='create', name='バニーの衣装で決めポーズ', s=dict(kind='kf', vpurpose='vu_cos', vstyle='vs_fashion', age='g20b', hlen='hl_l', wtheme='wt_bunny', mvp=['mp_turn', 'mp_kime'], bg='b_show', vshot='vh_full', vmove='vm_arc', light='l_spot', tone='o_gold', mood=['m_lux'], vaudio=['vo_music'], vmusic='vu_jazz', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
]

# =====================================================================
# 第7版：スマホの撮り方（鏡越しの自撮り・顔を隠す・フラッシュなど、ふだんの SNS の撮影技法）
# 体の一部を強調する角度（上からのぞきこむ・前かがみ）や、性的な見せ方は入れない
# =====================================================================
_new(dict(k='phone', t='スマホの撮り方（自撮り・鏡越しなど）', one=False, on=P, sec='cam', note='SNS でよく見る撮り方です。顔を隠す撮り方は、プライバシーを守りたいときにも使えます。', opts=[
  ['ph_mirror', '鏡越しの自撮り', '鏡に映った姿を、スマホで自撮りする（スマホも写る）', 'a mirror selfie, with the phone visible in the reflection', 'mirror selfie, holding phone'],
  ['ph_mirrorfull', '全身鏡で全身', '全身鏡の前で、全身を鏡越しに撮る', 'a full-length mirror selfie that shows the whole outfit', 'full body mirror selfie'],
  ['ph_elevator', 'エレベーターの鏡', 'エレベーターの鏡で撮る', 'a mirror selfie in an elevator', 'elevator mirror selfie'],
  ['ph_shopwin', 'ショーウィンドウに映る', 'ショーウィンドウのガラスに映った姿を撮る', 'a reflection in a shop window', 'shop window reflection'],
  ['ph_window', '窓の映り込み', '窓ガラスの映り込みが重なる', 'with reflections layered from a window', 'window reflection'],
  ['ph_facehide', 'スマホで顔を隠す', 'スマホで顔を隠す', 'the face hidden behind the phone', 'face hidden by phone'],
  ['ph_peace', 'ピースで目元を隠す', 'ピースした手で目元を少し隠す', 'a peace sign held over one eye', 'peace sign over eye'],
  ['ph_maskface', 'マスクで口元を隠す', 'マスクで口元を隠す', 'the lower face covered by a face mask', 'face mask'],
  ['ph_noface', '顔なしのコーデ写真', '顔は写さず、あごから足もとまでの服だけを写す（コーデの記録）', 'no face shown, framed from the chin down to the feet to show the outfit', 'outfit photo, face out of frame'],
  ['ph_hand', '手元だけ', 'スマホを持つ手元や小物だけを写す', 'only the hands and small items in frame', 'hands only'],
  ['ph_feet', '靴と足もと（真上から）', '靴と足もとを真上から写す（コーデの記録）', 'only the shoes and feet, shot from directly above', 'shoes from above'],
  ['ph_ultra', '0.5倍の超広角自撮り', '腕をのばし、スマホの超広角で景色ごと撮る自撮り', 'an ultra-wide 0.5x selfie with the arm extended, capturing the surroundings', 'ultra wide selfie'],
  ['ph_stick', '自撮り棒', '自撮り棒で少し離れて撮る', 'taken with a selfie stick from a short distance', 'selfie stick'],
  ['ph_timer', '置いたスマホのタイマー', '置いたスマホのセルフタイマーで撮る', 'taken with a self-timer on a propped-up phone', 'self timer photo'],
  ['ph_friend', '友だちが撮ったよう', '友だちが何気なく撮ったような写真', 'a casual shot as if taken by a friend', 'candid photo by a friend'],
  ['ph_flash', 'フラッシュをたく', 'スマホのフラッシュをたいて撮る（強い光と濃い影）', 'shot with the phone flash, with harsh light and hard shadows', 'phone flash photo'],
  ['ph_motion', 'わざと少しぶらす', 'わざと少しぶれた、勢いのあるスナップ', 'a slightly blurry, energetic snapshot', 'motion blur snapshot'],
  ['ph_crop', 'はしが切れた構図', 'はしが少し切れた、気取らない構図', 'casual framing with the edges slightly cut off', 'casual framing'],
  ['ph_phoneq', 'スマホらしい画質', 'スマートフォンのカメラで撮ったような自然な画質（少しのノイズと自動の明るさ）', 'the natural look of a smartphone camera, with slight noise and automatic exposure', 'smartphone photo, slight noise'],
  ['ph_portrait', 'スマホのポートレートモード', 'スマホのポートレートモードのように、背景だけをぼかす', 'like a phone portrait mode, with only the background blurred', 'phone portrait mode bokeh']]))
for _st in IMG_STEPS:
    if _st[0] == 'cam': _st[2].insert(0, 'phone')
IMG_ALIAS.update({'ph_mirror': 'ミラーセルフィー 鏡 自撮り', 'ph_mirrorfull': 'ミラーセルフィー 鏡 姿見', 'ph_facehide': '顔隠し', 'ph_noface': '顔なし 顔隠し コーデ', 'ph_ultra': '超広角 0.5', 'ph_feet': '足元コーデ'})
IMG_PRESETS += [
  dict(id='pf_mirror', c='life', name='全身鏡でコーデの自撮り', s=dict(kind='kf', purpose='pu_coord', ar='a34', style='s_photo', num='n1', age='g20b', hlen='hl_l', hstyle=['hs_yoshin'], wtheme='wt_korean', top=['tp_knit'], bottom='bt_wide', shoes='sh_loafer', acc=['ac_shoulder'], phone=['ph_mirrorfull', 'ph_facehide', 'ph_phoneq'], pose='p_stand', bg='b_bedroom', light='l_win', shot='c_full', tone='o_nat', mood=['m_calm'], real=['re_life', 're_cam'])),
  dict(id='pf_elevator', c='life', name='エレベーターの鏡で自撮り', s=dict(kind='kf', purpose='pu_story', ar='a916', style='s_photo', num='n1', age='g20b', hlen='hl_m', wtheme='wt_smart', outer='ot_trench', acc=['ac_shoulder'], phone=['ph_elevator', 'ph_phoneq'], expr='e_soft', pose='p_stand', light='l_soft', shot='c_full', tone='o_nat', mood=['m_calm'], real=['re_cam'])),
  dict(id='pf_flashnight', c='life', name='夜のフラッシュ自撮り（友だちと）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n2', rel='rl_friend', age='g20b', wtheme='wt_y2k', phone=['ph_flash', 'ph_motion', 'ph_crop'], expr='e_laugh', hand=['hd_peace'], pose='p_selfie', bg='b_city', time='t_night', shot='c_waist', tone='o_vivid', mood=['m_fun'], real=['re_cam'])),
  dict(id='pf_ultrawide', c='life', name='0.5倍の旅行自撮り', s=dict(kind='kf', purpose='pu_post', ar='a34', style='s_photo', num='n1', age='g30', hlen='hl_m', acc=['ac_sunglass'], wtheme='wt_casual', phone=['ph_ultra', 'ph_phoneq'], expr='e_laugh', pose='p_selfie', bg='b_euro', weather='we_clear', light='l_hard', tone='o_vivid', mood=['m_fun'], real=['re_cam'])),
  dict(id='pf_cafewin', c='life', name='カフェの窓の映り込み', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_film', num='n1', age='g20b', hlen='hl_l', wtheme='wt_natural', phone=['ph_window', 'ph_friend'], expr='e_calm', gaze='gz_far', pose='p_cup', bg='b_cafe', time='t_after', light='l_win', shot='c_waist', tone='o_film', mood=['m_quiet'], real=['re_cam'])),
  dict(id='pf_feet', c='life', name='足もとのコーデ（真上から）', s=dict(kind='kf', purpose='pu_coord', ar='a45', style='s_photo', num='n1', age='g20b', bottom='bt_wide', shoes='sh_dad', legw='lw_crew', phone=['ph_feet', 'ph_phoneq'], bg='b_city', light='l_soft', tone='o_nat', mood=['m_calm'], real=['re_wear'])),
  dict(id='pm_mirror', c='life', name='男性の全身鏡コーデ', s=dict(kind='km', purpose='pu_coord', ar='a34', style='s_photo', num='n1', age='g20b', hlen='hl_s', hstyle=['hs_center'], wtheme='wt_cityboy', top=['tp_shirt'], bottom='bt_wide', shoes='sh_sneak', phone=['ph_mirrorfull', 'ph_facehide', 'ph_phoneq'], pose='p_stand', bg='b_bedroom', light='l_win', shot='c_full', tone='o_nat', mood=['m_calm'], real=['re_life', 're_cam'])),
  dict(id='pm_shopwin', c='life', name='ショーウィンドウに映る男性', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_film', num='n1', age='g30', wtheme='wt_smart', outer='ot_chester', phone=['ph_shopwin', 'ph_friend'], expr='e_calm', gaze='gz_far', pose='p_walk', bg='b_city', time='t_blue', light='l_neon', tone='o_teal', mood=['m_cool'], real=['re_cam'])),
  dict(id='pm_timer', c='life', name='キャンプでタイマー撮影', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', num='n3', rel='rl_friend', age='g30', wtheme='wt_outdoor', phone=['ph_timer', 'ph_crop'], expr='e_laugh', pose='p_armsup', bg='b_camp', time='t_gold', light='l_back', shot='c_full', tone='o_warm', mood=['m_fun'], real=['re_cam'])),
]

# =====================================================================
# 第8版（2026-12-31）：人気の投稿の画像から読み取った、まだない要素
# 体を強調する角度・制服風の組み合わせ・特定の人に似せるセット・既存のキャラクターは入れない
# =====================================================================
def _place(k, x, after):
    """x の選択肢を after のすぐうしろへ動かす（小見出しは after と同じになる）"""
    o = _G[k]['opts']; it = next(v for v in o if v[0] == x); o.remove(it)
    o.insert(next(i for i, v in enumerate(o) if v[0] == after) + 1, it)
_ext('acc', [['ac_earmuff', 'ファーのイヤーマフ', 'ふわふわのイヤーマフ', 'fluffy faux-fur earmuffs', 'fluffy earmuffs'],
  ['ac_snood', 'ファーのスヌード', 'ふわふわのファーのスヌード', 'a fluffy faux-fur snood scarf', 'fluffy fur snood']])
_ext('fit', [['fi_sleeve', '萌え袖', '袖を手の甲までのばした萌え袖', 'sweater sleeves pulled down over the hands', 'sleeves past wrists']])
_ext('hand', [['hd_collar', 'えりもとに両手', 'マフラーやえりもとに両手を添えている', 'both hands resting at the collar near the chin', 'hands at collar'],
  ['hd_dpeace', 'ほおの横で両手ピース', 'ほおの横で両手のピースサインをしている', 'making a double peace sign beside the cheeks', 'double peace sign']])
_ext('pose', [['p_sidesit', '横ずわり', '足を横にくずして座っている', 'sitting on the ground with the legs folded to one side', 'sitting, legs folded to the side']])
_place('pose', 'p_sidesit', 'p_floor')
_ext('top', [['tp_collar', '丸襟のブラウス', 'レースの丸襟のブラウス', 'a blouse with a rounded lace collar', 'lace round collar blouse']])
_fo('top', ['tp_collar'])
_ext('wpat', [['wp_piping', 'ふちの色ちがい（パイピング）', 'ふちを別の色でふちどった配色', 'contrast piping along the edges', 'contrast piping']])
_ext('wtheme', [['wt_sw_frillbk', 'フリルのビキニ', 'ふちにフリルのついたビキニ', 'a bikini with frilled edges', 'frilled bikini']])
_place('wtheme', 'wt_sw_frillbk', 'wt_sw_frill')
_fo('wtheme', ['wt_sw_frillbk'])
IMG_CARE += ['wt_sw_frillbk']
IMG_COS.append('wt_sw_frillbk')
_ext('bg', [['b_illumist', 'イルミネーションの並木道', 'イルミネーションに包まれた並木道', 'on a tree-lined street wrapped in warm golden illuminations', 'illuminated tree-lined street, golden lights'],
  ['b_pinkroom', 'ピンクでそろえた部屋', 'ぬいぐるみと壁の電球でかざった、ピンクでそろえた部屋', 'in a pastel-pink room decorated with plush toys and warm string lights', 'pastel pink room, plush toys, string lights']])
_place('bg', 'b_illumist', 'b_neon')
_place('bg', 'b_pinkroom', 'b_bedroom')
_ext('makeup', [['mk_blushw', 'チークを広めに', '頬に広めにのせたピンクのチーク', 'soft pink blush swept broadly across the cheeks', 'pink blush across cheeks'],
  ['mk_aegyo', '涙袋を強調', 'ふっくら見せた涙袋', 'softly emphasized under-eye puffiness (aegyo-sal)', 'aegyo sal'],
  ['mk_circle', 'カラコン風の瞳', 'ふちのはっきりしたカラコン風の瞳', 'eyes with defined dark limbal rings, like circle lenses', 'circle lenses']])
IMG_ALIAS.update({'ac_earmuff': '耳あて イヤーマフラー 冬', 'ac_snood': 'マフラー ファー 冬', 'fi_sleeve': 'もえそで 袖', 'hd_collar': 'マフラー えりもと',
  'hd_dpeace': 'ダブルピース ピース', 'p_sidesit': '横座り すわる', 'tp_collar': '丸えり ピーターパンカラー 襟', 'wp_piping': 'パイピング ふちどり 配色',
  'wt_sw_frillbk': '水着 ビキニ フリル', 'b_illumist': 'イルミネーション クリスマス 冬 夜', 'b_pinkroom': 'ピンク 部屋 かわいい 自撮り',
  'mk_blushw': 'チーク 頬 量産型', 'mk_aegyo': '涙袋 なみだぶくろ', 'mk_circle': 'カラコン 瞳'})
IMG_PRESETS += [
  dict(id='pf_illumi', c='season', name='冬のイルミネーションで', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_l', hcol='hc_dbr', wtheme='wt_fem', outer='ot_duffle', top=['tp_cable'], acc=['ac_earmuff', 'ac_snood'], fit=['fi_sleeve'], expr='e_smile', gaze='gz_cam', hand=['hd_collar'], pose='p_stand', bg='b_illumist', season='se_win', time='t_night', light='l_illumi', lens='z_85', dof='d_bokeh', mood=['m_cozy'])),
  dict(id='pm_illumi', c='season', name='冬のイルミネーションを歩く男性', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g30', hlen='hl_s', hstyle=['hs_center'], wtheme='wt_smart', outer='ot_chester', top=['tp_knit'], acc=['ac_scarf'], expr='e_soft', gaze='gz_side', pose='p_walk', bg='b_illumist', season='se_win', time='t_night', light='l_illumi', lens='z_85', dof='d_bokeh')),
  dict(id='pf_pinkroom', c='life', name='ピンクの部屋で0.5倍の自撮り', s=dict(kind='kf', purpose='pu_post', ar='a916', style='s_photo', num='n1', age='g20b', hlen='hl_l', wtheme='wt_ryosan', makeup=['mk_blushw', 'mk_aegyo'], phone=['ph_ultra', 'ph_phoneq'], expr='e_soft', gaze='gz_cam', hand=['hd_peace'], pose='p_selfie', bg='b_pinkroom', light='l_soft')),
]

# ---------------------------------------------------------------------
# 同じ人物で作り続けるための「人物の例」（架空の人物。実在の人に似せるものではない）
# s には、顔・髪・体の項目だけを入れる（服・表情・ポーズ・場所は入れない）
# ---------------------------------------------------------------------
PERSON_KEYS = ['age', 'region', 'height', 'build', 'shoulder', 'prop', 'posture', 'fshape', 'eye', 'brow', 'eyecol', 'nose', 'lips', 'skint', 'fmark', 'beard', 'glasses',
               'hlen', 'hstyle', 'bang', 'htex', 'hcol', 'hcol2', 'makeup', 'skin']
IMG_PERSONS = [
  dict(id='pe_f1', g='f', name='明るい茶髪のセミロング', s=dict(age='g20a', region='rg_jp', height='ht_m', build='bd_slender', fshape='fs_oval', eye='ey_round', brow='br_nat', eyecol='ec_dbr', nose='ns_small', lips='lp_up', skint='st_light', hlen='hl_semi', hstyle=['hs_inner'], bang='bg_see', htex='tx_soft', hcol='hc_br', makeup=['mk_nat'], skin=['sk_glow'])),
  dict(id='pe_f2', g='f', name='黒髪ショートのクールな人', s=dict(age='g20b', region='rg_jp', height='ht_t', build='bd_slim', fshape='fs_long', eye='ey_almond', brow='br_str', eyecol='ec_bk', nose='ns_high', lips='lp_thin', skint='st_fair', hlen='hl_s', hstyle=['hs_str'], bang='bg_side', htex='tx_silk', hcol='hc_bk', makeup=['mk_line'], skin=['sk_matte'])),
  dict(id='pe_f3', g='f', name='やさしい雰囲気のボブ', s=dict(age='g30', region='rg_jp', height='ht_m', build='bd_avg', fshape='fs_round', eye='ey_down', brow='br_arch', eyecol='ec_lbr', nose='ns_round', lips='lp_full', skint='st_med', fmark=['fm_dimple'], hlen='hl_m', hstyle=['hs_wave'], bang='bg_cen', htex='tx_soft', hcol='hc_ash', makeup=['mk_cheek'], skin=['sk_pore'])),
  dict(id='pe_f4', g='f', name='上品なロングの40代', s=dict(age='g40', region='rg_jp', height='ht_m', build='bd_slender', posture='po_str', fshape='fs_oval', eye='ey_dbl', brow='br_arch', eyecol='ec_dbr', nose='ns_high', lips='lp_full', skint='st_fair', hlen='hl_l', hstyle=['hs_wave'], bang='bg_none', htex='tx_shine', hcol='hc_dbr', makeup=['mk_brown'], skin=['sk_age'])),
  dict(id='pe_f5', g='f', name='そばかすのある金髪', s=dict(age='g30', region='rg_eu', height='ht_t', build='bd_toned', fshape='fs_dia', eye='ey_almond', brow='br_nat', eyecol='ec_gr', nose='ns_high', lips='lp_wide', skint='st_light', fmark=['fm_freck'], hlen='hl_l', hstyle=['hs_natcurl'], bang='bg_side', htex='tx_soft', hcol='hc_blonde', makeup=['mk_light'], skin=['sk_pore'])),
  dict(id='pe_m1', g='m', name='さわやかなセンター分け', s=dict(age='g20b', region='rg_jp', height='ht_t', build='bd_slender', fshape='fs_oval', eye='ey_dbl', brow='br_str', eyecol='ec_dbr', nose='ns_high', lips='lp_up', skint='st_light', beard='be_none', hlen='hl_s', hstyle=['hs_center'], bang='bg_cen', htex='tx_silk', hcol='hc_bk', skin=['sk_matte'])),
  dict(id='pe_m2', g='m', name='がっしりした短髪', s=dict(age='g30', region='rg_jp', height='ht_t', build='bd_musc', shoulder=['sd_wide'], fshape='fs_square', eye='ey_almond', brow='br_bold', eyecol='ec_bk', nose='ns_wide', lips='lp_wide', skint='st_tan', beard='be_short', hlen='hl_vs', hstyle=['hs_fade'], bang='bg_none', htex='tx_matte', hcol='hc_bk', skin=['sk_tan'])),
  dict(id='pe_m3', g='m', name='めがねの40代', s=dict(age='g40', region='rg_jp', height='ht_m', build='bd_avg', fshape='fs_long', eye='ey_hood', brow='br_nat', eyecol='ec_dbr', nose='ns_high', lips='lp_thin', skint='st_med', glasses='gl_thin', beard='be_stub', hlen='hl_s', hstyle=['hs_side'], bang='bg_side', htex='tx_soft', hcol='hc_dbr', hcol2='c2_gray', skin=['sk_age'])),
  dict(id='pe_m4', g='m', name='白髪の60代', s=dict(age='g60', region='rg_jp', height='ht_m', build='bd_avg', posture='po_str', fshape='fs_oval', eye='ey_down', brow='br_thin', eyecol='ec_dbr', nose='ns_round', lips='lp_up', skint='st_med', fmark=['fm_line'], beard='be_gray', hlen='hl_s', hstyle=['hs_grayshort'], bang='bg_none', htex='tx_fine', hcol='hc_gr', skin=['sk_age'])),
  dict(id='pe_m5', g='m', name='ツイストパーマの20代', s=dict(age='g20b', region='rg_af', height='ht_t', build='bd_ath', fshape='fs_oval', eye='ey_big', brow='br_bold', eyecol='ec_dbr', nose='ns_wide', lips='lp_full', skint='st_deep', beard='be_stub', hlen='hl_s', hstyle=['hs_twist'], bang='bg_none', htex='tx_coily', hcol='hc_bk', skin=['sk_glow'])),
]

# =====================================================================
# 第9版（2026-12-31 夕）：小物の色・柄・素材、スマホケース、SNS 風の加工、撮る場所・持ち物・光の追加
# =====================================================================
_new(dict(k='icol', t='小物・持ち物の色', on=P, sec='item', kp='item', own=True, jp='持ち物や小物の色は、', jj='と', ep='Colors of props and accessories',
  note='スマホ・バッグ・持ち物・身につける小物の色です。服の色とは別に決められます。', opts=[
  ['ic_wh', '白', '白', 'white', 'white accessories'], ['ic_bk', '黒', '黒', 'black', 'black accessories'], ['ic_sil', 'シルバー', 'シルバー', 'silver', 'silver accessories'],
  ['ic_gold', 'ゴールド', 'ゴールド', 'gold', 'gold accessories'], ['ic_pink', 'パステルピンク', 'パステルピンク', 'pastel pink', 'pastel pink accessories'],
  ['ic_lav', 'ラベンダー', 'ラベンダー', 'lavender', 'lavender accessories'], ['ic_mint', 'ミントグリーン', 'ミントグリーン', 'mint green', 'mint green accessories'],
  ['ic_sky', '水色', '水色', 'light blue', 'light blue accessories'], ['ic_yellow', 'レモンイエロー', 'レモンイエロー', 'lemon yellow', 'yellow accessories'],
  ['ic_beige', 'ベージュ', 'ベージュ', 'beige', 'beige accessories'], ['ic_brown', 'ブラウン', 'ブラウン', 'brown', 'brown accessories'], ['ic_red', '赤', '赤', 'red', 'red accessories'],
  ['ic_navy', '紺', '紺', 'navy', 'navy accessories'], ['ic_dull', 'くすみカラー', 'くすんだやさしい色', 'soft muted colors', 'muted color accessories'],
  ['ic_vivid', 'ビビッドカラー', 'あざやかなビビッドカラー', 'vivid bright colors', 'vivid color accessories'], ['ic_clear', '透明（クリア）', '透明', 'clear and transparent', 'clear accessories'],
  ['ic_aurora', 'オーロラ（虹色に光る）', '虹色に光るオーロラカラー', 'iridescent aurora colors', 'iridescent accessories'], ['ic_mono', 'モノトーン', '白黒のモノトーン', 'black-and-white monochrome', 'monochrome accessories'],
  ['ic_match', '服と同じ色', '服の色とそろえた色', 'colors matched to the outfit', 'color-coordinated accessories'], ['ic_accent', '服の差し色', '服に差し色を入れる色', 'an accent color that pops against the outfit', 'accent color accessories']]))
_new(dict(k='ipat', t='小物・持ち物の柄と素材', on=P, sec='item', kp='item', own=True, jp='持ち物や小物の柄と素材は、', ep='Patterns and materials of props and accessories', opts=[
  ['ip_plain', '無地', '無地', 'plain and solid', 'plain'], ['ip_gingham', 'ギンガムチェック', 'ギンガムチェック', 'gingham check', 'gingham pattern'], ['ip_check', 'チェック', 'チェック', 'checks', 'checkered pattern'],
  ['ip_flower', '花柄', '花柄', 'a floral print', 'floral pattern'], ['ip_dot', '水玉', '水玉', 'polka dots', 'polka dot pattern'], ['ip_stripe', 'ストライプ', 'ストライプ', 'stripes', 'striped'],
  ['ip_heart', 'ハート柄', 'ハート柄', 'a heart print', 'heart pattern'], ['ip_star', '星柄', '星柄', 'a star print', 'star pattern'], ['ip_leopard', 'レオパード柄', 'レオパード柄', 'a leopard print', 'leopard print'],
  ['ip_marble', 'マーブル', 'マーブル模様', 'a marble pattern', 'marble pattern'], ['ip_retro', 'レトロ柄', 'レトロな柄', 'a retro pattern', 'retro pattern'],
  ['ip_glitter', 'ラメ・グリッター', 'ラメのきらめき', 'sparkly glitter', 'glitter'], ['ip_pearl', 'パール', 'パールのかざり', 'pearl embellishments', 'pearls'],
  ['ip_rhine', 'ラインストーン（ビジュー）', 'きらきらのラインストーン', 'sparkling rhinestones', 'rhinestones'], ['ip_ribbon', 'リボンつき', 'リボンのかざり', 'ribbon details', 'ribbon details'],
  ['ip_puffy', 'ぷっくり立体', 'ぷっくりした立体のかざり', 'puffy 3D decorations', 'puffy 3d decorations'], ['ip_pressed', '押し花', '押し花', 'pressed flowers', 'pressed flowers'],
  ['ip_leather', 'レザー', 'レザー', 'leather', 'leather'], ['ip_quilt', 'キルティング', 'キルティング', 'quilted fabric', 'quilted'], ['ip_fur', 'ファー', 'ふわふわのファー', 'fluffy faux fur', 'faux fur'],
  ['ip_wicker', 'かご編み', 'かご編み', 'woven wicker', 'wicker'], ['ip_denim', 'デニム', 'デニム', 'denim', 'denim'], ['ip_canvas', 'キャンバス地', 'キャンバス地', 'canvas fabric', 'canvas'],
  ['ip_wood', '木目', '木目', 'wood grain', 'wood grain'], ['ip_metal', 'メタリック', 'メタリックなつや', 'a metallic sheen', 'metallic'], ['ip_matte', 'マット（つや消し）', 'つや消しのマット', 'a matte finish', 'matte finish']]))
_insert_after('act', 'item', ['icol', 'ipat'])
_new(dict(k='pcase', t='スマホケース', one=True, on=P, sec='item', kp='item', own=True, jp='スマホケースは、', ep='Phone case',
  note='鏡越しの自撮りや、スマホを持つ写真で写ります。', opts=[
  ['pc_clear', '透明なクリアケース', '透明なクリアケース', 'a clear transparent phone case', 'clear phone case'],
  ['pc_strap', 'ショルダーストラップつき', '肩からさげるショルダーストラップつきのケース', 'a phone case with a crossbody shoulder strap', 'phone shoulder strap'],
  ['pc_ring', 'スマホリングつき', '背面にスマホリングをつけたケース', 'a phone case with a finger ring holder on the back', 'phone ring holder'],
  ['pc_grip', '丸いグリップつき', '背面に丸いグリップをつけたケース', 'a phone case with a round pop-out grip on the back', 'phone grip'],
  ['pc_book', '手帳型', '手帳型のケース', 'a folio wallet-style phone case', 'folio phone case'], ['pc_card', 'カード入れつき', 'カードを入れたクリアケース', 'a clear phone case with a card tucked inside', 'card holder phone case'],
  ['pc_glitter', 'ラメ入り', 'ラメがきらめくケース', 'a glittery phone case', 'glitter phone case'], ['pc_flower', '押し花入り', '押し花を入れたクリアケース', 'a clear phone case with pressed flowers inside', 'pressed flower phone case'],
  ['pc_photo', '写真を入れたクリア', '自分で撮った写真を入れたクリアケース', 'a clear phone case with a personal photo inside', 'photo insert phone case'],
  ['pc_mirror', 'ミラーつき', '背面がミラーになったケース', 'a phone case with a mirrored back', 'mirror phone case'], ['pc_puffy', 'ぷっくり立体', 'ぷっくりした立体のシリコンケース', 'a puffy 3D silicone phone case', 'puffy silicone phone case'],
  ['pc_fur', 'ふわふわのファー', 'ふわふわのファーのケース', 'a fluffy faux-fur phone case', 'fluffy phone case'], ['pc_leather', 'レザー', 'シンプルなレザーのケース', 'a simple leather phone case', 'leather phone case'],
  ['pc_simple', '黒のシンプル', '黒いシンプルなケース', 'a plain black phone case', 'black phone case'], ['pc_pastel', 'パステルの無地', 'パステルカラーの無地のケース', 'a plain pastel phone case', 'pastel phone case'],
  ['pc_beads', 'ビーズのストラップ', 'ビーズのストラップをつけたケース', 'a phone case with a beaded strap charm', 'beaded phone strap']]))
_insert_after('cam', 'phone', ['pcase'])
_new(dict(k='post', t='SNS 風の加工', sec='color', own=True, jp='仕上げの加工は、', ep='Photo editing',
  note='写真にあとからのせる加工です。色調（上の「色」）とあわせて使えます。', opts=[
  ['po_doodle', '手書きの落書き', '白いペンの手書きの落書きやメモを重ねた加工', 'hand-drawn white doodles and notes drawn over the photo', 'doodles over photo'],
  ['po_sticker', 'シールやスタンプ', 'かわいいシールやスタンプを重ねた加工', 'cute stickers and stamps layered over the photo', 'stickers over photo'],
  ['po_date', '日付の写し込み', 'すみに日付が写し込まれた写真', 'a date stamp printed in the corner, like an old digital camera', 'date stamp'],
  ['po_border', '白いフチ', '白いフチどりのある写真', 'a white border framing the photo', 'white photo border'],
  ['po_collage', 'コラージュ', '何枚かの写真をならべたコラージュ', 'a collage of several photos arranged together', 'photo collage'],
  ['po_split', '2枚くらべ（ビフォー・アフター）', '左右に2枚をならべたくらべ写真', 'a side-by-side two-panel comparison', 'side by side two panels'],
  ['po_leak', '光もれ', 'フィルムの光もれのような、にじむ光', 'warm film light leaks', 'light leaks'], ['po_grain', '粒子（ざらつき）', 'ざらっとした粒子をのせた加工', 'added film grain', 'film grain'],
  ['po_vignette', 'まわりを暗く（ビネット）', 'まわりを少し暗くした加工', 'a soft vignette around the edges', 'vignette'],
  ['po_soft', 'ふんわり明るい加工', '明るくふんわりした、やさしい加工', 'a soft, bright and airy edit', 'soft bright edit'],
  ['po_glow', '光のにじみ（ソフトフォーカス）', '光がふんわりにじむソフトフォーカス', 'a dreamy soft-focus glow', 'soft focus glow'],
  ['po_glitch', 'グリッチ', 'デジタルのずれとノイズのグリッチ', 'a digital glitch effect', 'glitch effect']]))
_insert_after('fin', 'era', ['post'])
_ext('bg', [
  ['b_fitting', '試着室', 'カーテンと大きな鏡のある、服屋の試着室', 'in a clothing store fitting room with a curtain and a large mirror', 'fitting room, curtain, large mirror'],
  ['b_entrance', '玄関の姿見', '玄関の姿見（全身が映る鏡）の前', 'in front of a full-length mirror in a home entryway', 'entryway, full-length mirror'],
  ['b_kcafe', '白い韓国風カフェ', '白でまとめた韓国風のカフェ', 'in a minimalist all-white Korean-style cafe', 'white minimalist cafe'],
  ['b_bookstore', '本屋', '本屋の棚の間', 'among the shelves of a bookstore', 'bookstore'],
  ['b_vending', '夜の自販機の前', '夜に明るく光る自動販売機の前', 'in front of brightly glowing vending machines at night', 'vending machines at night'],
  ['b_laundry', 'コインランドリー', 'レトロなコインランドリー', 'in a retro coin laundromat with rows of washing machines', 'coin laundromat'],
  ['b_vintage', '古着屋', '服のラックがならぶ古着屋', 'inside a vintage clothing shop lined with clothing racks', 'vintage clothing store'],
  ['b_record', 'レコード店', 'レコードがならぶレコード店', 'inside a record shop with crates of vinyl records', 'record store'],
  ['b_florist', '花屋', '花があふれる花屋の店先', 'in front of a flower shop overflowing with blooms', 'flower shop'],
  ['b_mall', 'ショッピングモール', 'ショッピングモールの吹き抜け', 'in the bright atrium of a shopping mall', 'shopping mall atrium'],
  ['b_scramble', 'スクランブル交差点', '人が行きかうスクランブル交差点', 'at a busy scramble crossing in the city', 'scramble crossing'],
  ['b_footbridge', '歩道橋', '街を見下ろす歩道橋の上', 'on a pedestrian overpass above a busy street', 'pedestrian overpass'],
  ['b_busstop', 'バス停', '街角のバス停', 'at a bus stop on a street corner', 'bus stop'],
  ['b_photobooth', 'プリ機のブース', '明るい照明のプリントシール機のブースの中', 'inside a brightly lit Japanese photo sticker booth', 'purikura photo booth'],
  ['b_ferris', '観覧車のゴンドラ', '観覧車のゴンドラの中', 'inside a Ferris wheel gondola with a view over the city', 'ferris wheel gondola'],
  ['b_planet', 'プラネタリウム', 'プラネタリウムの星空の下', 'under the starry dome of a planetarium', 'planetarium'],
  ['b_greenhouse', '植物園の温室', '植物園のガラスの温室', 'inside a glass greenhouse at a botanical garden', 'glass greenhouse'],
  ['b_observ', '展望台', '展望台のガラス窓の前', 'by the tall glass windows of an observation deck', 'observation deck'],
  ['b_expo', '展示会のブース', '展示会のブース', 'at a trade show booth', 'trade show booth']])
for _x, _a in [('b_entrance', 'b_window'), ('b_kcafe', 'b_cafe'), ('b_bookstore', 'b_lib'), ('b_expo', 'b_showroom'), ('b_laundry', 'b_conv'), ('b_vending', 'b_conv'),
               ('b_scramble', 'b_city'), ('b_mall', 'b_city'), ('b_record', 'b_harajuku'), ('b_vintage', 'b_harajuku'), ('b_fitting', 'b_harajuku'), ('b_florist', 'b_market'),
               ('b_footbridge', 'b_bridge'), ('b_busstop', 'b_station'), ('b_ferris', 'b_amuse'), ('b_planet', 'b_aqua'), ('b_greenhouse', 'b_zoo'), ('b_photobooth', 'b_arcade'), ('b_observ', 'b_roof')]:
    _place('bg', _x, _a)
IMG_CARE += ['b_fitting']
IMG_CARE_NG['bg'] = ['b_fitting']
_ext('item', [
  ['i_filmcam', 'フィルムカメラ', 'コンパクトなフィルムカメラ', 'a compact film camera', 'compact film camera'], ['i_planner', '手帳', '手帳', 'a planner notebook', 'planner'],
  ['i_bottle', 'ペットボトルの飲み物', 'ペットボトルの飲み物', 'a plastic bottle of drink', 'plastic bottle drink'], ['i_can', '缶の飲み物', '缶の飲み物', 'a can of soda', 'soda can'],
  ['i_handmirror', '手鏡', '小さな手鏡', 'a small hand mirror', 'hand mirror'], ['i_lipstick', 'リップ（口紅）', 'リップ', 'a lipstick', 'lipstick'],
  ['i_perfume', '香水のびん', '香水のびん', 'a perfume bottle', 'perfume bottle'], ['i_oneflower', '一輪の花', '一輪の花', 'a single flower', 'single flower'],
  ['i_hanger', 'ハンガーにかけた服', 'ハンガーにかけた服', 'clothes on a hanger', 'clothes on hanger'], ['i_handfan', 'ハンディファン', '小さなハンディファン', 'a small handheld electric fan', 'handheld fan'],
  ['i_newspaper', '新聞', 'たたんだ新聞', 'a folded newspaper', 'newspaper'], ['i_donut', 'ドーナツ', 'ドーナツ', 'a donut', 'donut'], ['i_onigiri', 'おにぎり', 'おにぎり', 'an onigiri rice ball', 'onigiri']])
_ext('light', [
  ['l_vending', '自販機の明かり', '自動販売機の白い明かり', 'the bright white glow of vending machines', 'vending machine glow'],
  ['l_fairy', 'ガーランドライト', '小さな電球のガーランドライトのやさしい光', 'the soft glow of warm fairy string lights', 'fairy lights'],
  ['l_phonelight', 'スマホのライト', 'スマホのライトで照らした光', 'lit by a smartphone flashlight', 'phone flashlight'],
  ['l_booth', 'プリ機のような正面の光', 'プリ機のような明るく均一な正面の光', 'bright, even frontal light like a photo sticker booth', 'bright even frontal light']])
IMG_ALIAS.update({'b_fitting': 'フィッティングルーム 更衣 試着 鏡', 'b_entrance': '姿見 玄関 鏡 コーデ', 'b_kcafe': 'かんこく カフェ 白', 'b_vending': '自動販売機 じはんき 夜',
  'b_laundry': 'コインランドリー 洗濯', 'b_vintage': 'ふるぎ ヴィンテージ', 'b_photobooth': 'プリクラ プリ シール', 'b_ferris': 'かんらんしゃ', 'b_scramble': '交差点 渋谷',
  'b_expo': '展示会 ブース イベント', 'pc_clear': 'スマホケース ケース', 'pc_strap': 'スマホショルダー ストラップ', 'i_handfan': 'ハンディ 扇風機 携帯扇風機',
  'i_filmcam': 'カメラ フィルム', 'l_fairy': 'ガーランド 電球 フェアリーライト', 'po_doodle': '落書き らくがき 手書き', 'po_sticker': 'シール スタンプ'})
IMG_PRESETS += [
  dict(id='pf_fitting', c='life', name='試着室の鏡越しにコーデを確かめる', s=dict(kind='kf', purpose='pu_post', ar='a916', style='s_photo', num='n1', age='g20b', hlen='hl_l', wtheme='wt_fem', top=['tp_knit'], bottom='bt_flare', shoes='sh_strap', phone=['ph_mirror', 'ph_phoneq'], pcase='pc_clear', icol=['ic_pink'], expr='e_soft', pose='p_stand', bg='b_fitting', light='l_soft')),
  dict(id='pm_fitting', c='life', name='試着室の鏡で全身を確かめる男性', s=dict(kind='km', purpose='pu_post', ar='a916', style='s_photo', num='n1', age='g20b', hlen='hl_s', wtheme='wt_smart', outer='ot_jacket', top=['tp_tee'], bottom='bt_wide', shoes='sh_sneak', phone=['ph_mirrorfull', 'ph_phoneq'], pcase='pc_simple', pose='p_stand', bg='b_fitting', light='l_soft')),
  dict(id='pf_entrance', c='life', name='玄関の姿見で今日のコーデ', s=dict(kind='kf', purpose='pu_post', ar='a916', style='s_photo', num='n1', age='g30', hlen='hl_m', wtheme='wt_casual', outer='ot_trench', top=['tp_border'], bottom='bt_jeans', shoes='sh_flats', phone=['ph_mirrorfull', 'ph_noface'], pcase='pc_strap', icol=['ic_beige'], bg='b_entrance', light='l_soft')),
  dict(id='pf_phonecase', c='life', name='スマホケースを見せる手元の写真', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', phone=['ph_hand'], item=['i_phone'], pcase='pc_flower', icol=['ic_lav'], nail='nl_pink', bg='b_cafe', light='l_soft', dof='d_bokeh')),
  dict(id='pf_vending', c='life', name='夜の自販機の前で', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_semi', wtheme='wt_street', outer='ot_blouson', item=['i_can'], expr='e_smile', pose='p_stand', phone=['ph_flash'], bg='b_vending', time='t_night', light='l_vending')),
  dict(id='pm_laundry', c='life', name='コインランドリーで本を読む男性', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g30', hlen='hl_s', wtheme='wt_casual', top=['tp_sweat'], bottom='bt_wide', shoes='sh_sneak', item=['i_book'], expr='e_calm', pose='p_sit', bg='b_laundry', light='l_soft', cam='cm_film')),
  dict(id='pf_oneflower', c='life', name='花屋の店先で一輪の花を', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g30', hlen='hl_l', wtheme='wt_natural', dress='dr_long', item=['i_oneflower'], expr='e_soft', pose='p_stand', bg='b_florist', light='l_soft', dof='d_bokeh')),
  dict(id='pf_ferris', c='life', name='観覧車のゴンドラから街を見る', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', num='n1', age='g20b', hlen='hl_semi', wtheme='wt_fem', outer='ot_chester', expr='e_smile', gaze='gz_far', pose='p_window', bg='b_ferris', light='l_soft')),
]

# =====================================================================
# 第10版（2026-12-31 夜）：場面（こんな場面）・料理と飲み物・手のしぐさ・表情・ポーズ・仕事の拡充
# =====================================================================
def _divadd(k, label, opts):
    """小見出し label の最後に opts を足す。小見出しがなければ、最後に新しく作る"""
    g = _G[k]; _ext(k, opts); ids = [o[0] for o in opts]
    for x in ids: g['opts'] = [o for o in g['opts'] if o[0] != x]
    byid = {o[0]: o for o in opts}
    if label in (g.get('div') or {}).values():
        cur, last = None, None
        for i, o in enumerate(g['opts']):
            if o[0] in g['div']: cur = g['div'][o[0]]
            if cur == label: last = i
        for j, x in enumerate(ids): g['opts'].insert(last + 1 + j, byid[x])
    else:
        g.setdefault('div', {})[ids[0]] = label; g['opts'] += [byid[x] for x in ids]
S_ = lambda i, l, ja, en, tg: [i, l, ja + ('場面' if ja[-1] in 'るたいう' else 'の場面'), 'a scene of ' + en, tg]
_divadd('scene', '仕事・学び', [
  S_('sc_deal', '商談', 'お客さまと商談をしている', 'a business negotiation with a client', 'business meeting with client'),
  S_('sc_online', 'オンラインの打ち合わせ', 'パソコンでオンラインの打ち合わせをしている', 'an online video meeting on a laptop', 'online video meeting'),
  S_('sc_phonecall', '電話で対応する', 'デスクで電話の対応をしている', 'handling a phone call at a desk', 'phone call at desk'),
  S_('sc_chorei', '朝礼', '朝礼で話を聞いている', 'a morning team briefing', 'morning briefing'),
  S_('sc_newhire', '新人のあいさつ', '新しく入った人が職場であいさつをしている', 'a new employee introducing themselves to the team', 'new employee greeting'),
  S_('sc_expo', '展示会で説明する', '展示会のブースで来た人に説明している', 'explaining products to visitors at a trade show booth', 'trade show explanation'),
  S_('sc_open', '開店の準備', '店の開店の準備をしている', 'preparing a shop before opening', 'shop opening preparation'),
  S_('sc_inspect', '点検する', '現場で設備を点検している', 'inspecting equipment on site', 'equipment inspection'),
  S_('sc_lab', '研究・実験', '研究室で実験をしている', 'conducting an experiment in a lab', 'lab experiment'),
  S_('sc_teach', '授業をする', '先生として授業をしている', 'teaching a class as an instructor', 'teaching a class'),
  S_('sc_chefwork', '厨房で調理する', '厨房で料理を作っている', 'cooking in a professional kitchen', 'professional kitchen cooking'),
  S_('sc_deliver', '配達する', '荷物を配達している', 'delivering packages', 'package delivery'),
  S_('sc_farmwork', '畑仕事', '畑で作物の世話をしている', 'tending crops in a field', 'farm work'),
  S_('sc_break', '休憩室で一息', '休憩室でひと息ついている', 'taking a short break in a break room', 'break room'),
  S_('sc_overtime', '夜のオフィス', '夜のオフィスで仕事を続けている', 'working late in an office at night', 'working late'),
  S_('sc_biztrip', '出張', '出張で移動している', 'traveling on a business trip', 'business trip'),
  S_('sc_lang', '語学の勉強', '語学の勉強をしている', 'studying a foreign language', 'language study'),
  S_('sc_coding', 'プログラミング', 'パソコンでプログラムを書いている', 'writing code on a computer', 'coding')])
_divadd('scene', '暮らし', [
  S_('sc_coffee', '朝のコーヒー', '朝のコーヒーを楽しんでいる', 'enjoying a morning coffee', 'morning coffee'),
  S_('sc_laundry', '洗濯物をたたむ', '洗濯物をたたんでいる', 'folding laundry at home', 'folding laundry'),
  S_('sc_skincare', '寝る前のスキンケア', '寝る前にスキンケアをしている', 'doing a skincare routine before bed', 'skincare routine'),
  S_('sc_pet', 'ペットと遊ぶ', 'ペットと遊んでいる', 'playing with a pet', 'playing with pet'),
  S_('sc_dogwalk', '犬の散歩', '犬の散歩をしている', 'walking a dog', 'dog walking'),
  S_('sc_family', '家族でごはん', '家族で食卓をかこんでいる', 'a family meal around the table', 'family dinner'),
  S_('sc_water', '植物に水やり', '植物に水をやっている', 'watering plants', 'watering plants'),
  S_('sc_parcel', '荷物を受けとる', '玄関で荷物を受けとっている', 'receiving a package at the door', 'receiving package'),
  S_('sc_meetup', '待ち合わせ', '駅前で待ち合わせをしている', 'waiting to meet someone in front of a station', 'waiting to meet'),
  S_('sc_rainshelter', '雨宿り', '軒下で雨宿りをしている', 'sheltering from the rain under an awning', 'sheltering from rain'),
  S_('sc_diary', '日記を書く', '日記を書いている', 'writing in a diary', 'writing diary'),
  S_('sc_phonetime', 'スマホを見る', 'スマホを見てくつろいでいる', 'relaxing while looking at a smartphone', 'looking at smartphone')])
_divadd('scene', 'おでかけ・行事', [
  S_('sc_airport', '空港で出発を待つ', '空港で出発を待っている', 'waiting for a flight at the airport', 'airport waiting'),
  S_('sc_drive', 'ドライブ', 'ドライブを楽しんでいる', 'enjoying a drive', 'road trip drive'),
  S_('sc_amuse', '遊園地', '遊園地で遊んでいる', 'having fun at an amusement park', 'amusement park'),
  S_('sc_aquarium', '水族館', '水族館を見てまわっている', 'strolling through an aquarium', 'aquarium visit'),
  S_('sc_streetfood', '食べ歩き', '屋台や店で食べ歩きをしている', 'trying street food while strolling', 'street food tour'),
  S_('sc_thrift', '古着屋めぐり', '古着屋をめぐっている', 'browsing vintage clothing shops', 'thrift shopping'),
  S_('sc_nightview', '夜景を見る', '夜景を見ている', 'looking out over a city night view', 'night view'),
  S_('sc_stars', '星を見る', '星空を見上げている', 'stargazing under the night sky', 'stargazing'),
  S_('sc_autumn', '紅葉狩り', '紅葉を楽しんでいる', 'enjoying autumn leaves', 'autumn leaves viewing'),
  S_('sc_berry', 'いちご狩り', 'いちご狩りをしている', 'picking strawberries at a farm', 'strawberry picking'),
  S_('sc_abroad', '海外旅行', '海外の街を旅している', 'traveling in a foreign city', 'traveling abroad'),
  S_('sc_photospot', '写真スポットで撮る', '人気の写真スポットで写真を撮っている', 'taking photos at a popular photo spot', 'photo spot'),
  S_('sc_halloween', 'ハロウィンの街', 'ハロウィンでにぎわう街を歩いている', 'walking through a festive Halloween street', 'halloween street'),
  S_('sc_nye', '年越し', '年越しのカウントダウンをしている', 'counting down to the New Year', 'new year countdown'),
  S_('sc_osechi', 'おせちを食べる', 'お正月におせち料理を食べている', 'eating osechi New Year dishes', 'osechi new year'),
  S_('sc_welcome', '歓迎会・送別会', '職場の歓迎会や送別会をしている', 'a welcome or farewell party with coworkers', 'farewell party'),
  S_('sc_newyearparty', '新年会・忘年会', '新年会や忘年会で乾杯している', 'toasting at a year-end or New Year party', 'year end party toast')])
_divadd('scene', 'スポーツ', [
  S_('sc_volley', 'バレーボール', 'バレーボールをしている', 'playing volleyball', 'volleyball'), S_('sc_tabletennis', '卓球', '卓球をしている', 'playing table tennis', 'table tennis'),
  S_('sc_badminton', 'バドミントン', 'バドミントンをしている', 'playing badminton', 'badminton'), S_('sc_boulder', 'ボルダリング', 'ボルダリングをしている', 'bouldering on a climbing wall', 'bouldering'),
  S_('sc_bowling', 'ボウリング', 'ボウリングをしている', 'bowling', 'bowling'), S_('sc_pilates', 'ピラティス', 'ピラティスをしている', 'doing pilates', 'pilates'),
  S_('sc_esports', 'eスポーツ', 'eスポーツの大会でゲームをしている', 'competing in an esports tournament', 'esports tournament'),
  S_('sc_watchgame', 'スポーツ観戦', 'スタジアムでスポーツを観戦している', 'watching a game at a stadium', 'watching sports at stadium')])
_divadd('scene', '趣味・習いごと', [
  S_('sc_cookclass', '料理教室', '料理教室で料理を習っている', 'learning to cook in a cooking class', 'cooking class'),
  S_('sc_knit', '編み物', '編み物をしている', 'knitting', 'knitting'), S_('sc_bread', 'パン作り', 'パンを作っている', 'baking bread', 'baking bread'),
  S_('sc_videoedit', '動画の編集', 'パソコンで動画を編集している', 'editing a video on a computer', 'video editing'),
  S_('sc_bookclub', '読書会', '読書会で感想を話している', 'sharing thoughts at a book club', 'book club'),
  S_('sc_workshop', 'ワークショップ', 'ワークショップで手を動かしている', 'taking part in a hands-on workshop', 'workshop'),
  S_('sc_kitsuke', '着物の着付け', '着物を着付けている', 'being dressed in a kimono', 'kimono dressing')])
_divadd('scene', '芸能・メディア・推し活', [
  S_('sc_magazine', '雑誌の撮影', 'スタジオで雑誌の撮影をしている', 'a magazine photo shoot in a studio', 'magazine photo shoot'),
  S_('sc_press', '記者会見・発表会', '記者会見や発表会でフラッシュを浴びている', 'a press conference with camera flashes', 'press conference'),
  S_('sc_redcarpet', 'レッドカーペット', 'レッドカーペットを歩いている', 'walking the red carpet at a premiere', 'red carpet'),
  S_('sc_stagegreet', '舞台あいさつ', '映画の舞台あいさつをしている', 'a stage greeting at a film premiere', 'stage greeting'),
  S_('sc_tvstudio', 'テレビの収録', 'テレビ番組のスタジオで収録をしている', 'recording a TV show in a studio', 'tv studio recording'),
  S_('sc_radio', 'ラジオの収録', 'ラジオのブースでマイクに向かって話している', 'speaking into a microphone in a radio booth', 'radio booth'),
  S_('sc_mvshoot', 'ミュージックビデオの撮影', 'ミュージックビデオを撮影している', 'filming a music video', 'music video shoot'),
  S_('sc_cmshoot', 'CM・広告の撮影', '広告の撮影現場で撮影している', 'a commercial shoot on set', 'commercial shoot'),
  S_('sc_filmset', '映画の撮影現場', '映画の撮影現場にいる', 'being on a movie set', 'movie set'),
  S_('sc_runway', 'ファッションショー', 'ファッションショーのランウェイを歩いている', 'walking the runway at a fashion show', 'fashion show runway'),
  S_('sc_backstage', 'ライブの舞台裏', 'ライブの舞台裏で出番を待っている', 'waiting backstage before a live show', 'backstage'),
  S_('sc_rehearsal', 'リハーサル', 'ステージでリハーサルをしている', 'rehearsing on stage', 'rehearsal'),
  S_('sc_greenroom', '楽屋でヘアメイク', '楽屋でヘアメイクをしてもらっている', 'getting hair and makeup done in a dressing room', 'dressing room hair and makeup'),
  S_('sc_interviewed', '取材を受ける', 'インタビューの取材を受けている', 'being interviewed by a reporter', 'being interviewed'),
  S_('sc_location', '番組のロケ', '番組のロケで街を歩いている', 'filming a TV segment on location in the city', 'tv location shoot'),
  S_('sc_signing', 'サイン会', 'サイン会でサインをしている', 'signing autographs at a signing event', 'autograph signing'),
  S_('sc_fanmeet', 'ファンミーティング', 'ファンミーティングで話している', 'talking at a fan meeting event', 'fan meeting'),
  S_('sc_merch', 'ライブの物販', 'ライブ会場の物販に並んでいる', 'lining up at a concert merchandise booth', 'concert merch line'),
  S_('sc_oshibday', '推しの誕生日を祝う', '推しの色でかざって誕生日を祝っている', 'celebrating a favorite performer\'s birthday with decorations in their color', 'fan birthday celebration'),
  S_('sc_ensei', '遠征の旅', 'ライブに行くために遠くまで旅している', 'traveling far to attend a concert', 'concert trip')])
_divadd('scene', '人生の節目', [
  S_('sc_pass', '合格を喜ぶ', '試験の合格を喜んでいる', 'celebrating passing an exam', 'celebrating passing exam'),
  S_('sc_offer', '内定の知らせ', '内定の知らせを受けて喜んでいる', 'rejoicing at receiving a job offer', 'job offer joy'),
  S_('sc_firstday', '初出勤', '初出勤の日に職場に向かっている', 'heading to work on the first day of a new job', 'first day at work'),
  S_('sc_gradu', '大学の卒業式', '大学の卒業式で、はかま姿で記念撮影をしている', 'a university graduation ceremony photo in hakama', 'university graduation hakama'),
  S_('sc_propose', 'プロポーズ', 'プロポーズをしている', 'a marriage proposal', 'marriage proposal'),
  S_('sc_newhome', '新しい家', '新しい家の鍵を受けとっている', 'receiving the keys to a new home', 'new home keys'),
  S_('sc_retire', '定年のお祝い', '定年退職を花束で祝われている', 'being celebrated with flowers at retirement', 'retirement celebration'),
  S_('sc_kanreki', '還暦のお祝い', '還暦を家族に祝われている', 'a family celebrating a 60th birthday', '60th birthday celebration'),
  S_('sc_golden', '金婚式', '金婚式を祝っている', 'celebrating a golden wedding anniversary', 'golden wedding anniversary')])
_divadd('fdish', '丼・麺・鍋', [
  ['fd_biangbiang', 'ビャンビャン麺', '辣油をかけた幅広のビャンビャン麺', 'wide hand-pulled biangbiang noodles topped with chili oil', 'biangbiang noodles'],
  ['fd_malatang', '麻辣湯（マーラータン）', '好きな具を選んだピリ辛の麻辣湯', 'a bowl of spicy malatang soup with assorted toppings', 'malatang soup'],
  ['fd_hotpot', '火鍋', '2種類のスープの火鍋', 'a bubbling Chinese hot pot with a spicy and a mild broth', 'chinese hot pot'],
  ['fd_champon', 'ちゃんぽん', '野菜たっぷりのちゃんぽん', 'champon noodle soup loaded with vegetables and seafood', 'champon noodles'],
  ['fd_jingisukan', 'ジンギスカン', '鉄なべで焼くジンギスカン', 'jingisukan, grilled lamb on a domed iron skillet', 'jingisukan grilled lamb']])
_divadd('fdish', '洋食', [
  ['fd_hayashi', 'ハヤシライス', 'ハヤシライス', 'hayashi rice with a rich demi-glace beef sauce', 'hayashi rice'],
  ['fd_beefstew', 'ビーフシチュー', 'じっくり煮こんだビーフシチュー', 'a slow-cooked beef stew', 'beef stew']])
_divadd('fdish', 'アジア・世界の料理', [
  ['fd_kchicken', '韓国風フライドチキン', '甘辛いたれの韓国風フライドチキン', 'Korean fried chicken glazed in a sweet and spicy sauce', 'korean fried chicken'],
  ['fd_tteok', 'トッポッキ', '赤いたれのトッポッキ', 'tteokbokki rice cakes in a red chili sauce', 'tteokbokki'],
  ['fd_kimbap', 'キンパ', '切り口が見えるキンパ', 'sliced kimbap rolls showing colorful fillings', 'kimbap'],
  ['fd_corndog', 'チーズハットグ', 'チーズがのびるハットグ', 'a Korean cheese corn dog with stretchy cheese', 'cheese corn dog'],
  ['fd_kaoman', 'カオマンガイ', 'ゆで鶏をのせたカオマンガイ', 'khao man gai, poached chicken over fragrant rice', 'khao man gai'],
  ['fd_falafel', 'ファラフェル', 'ファラフェルのピタサンド', 'a pita sandwich with falafel and fresh vegetables', 'falafel pita'],
  ['fd_churrasco', 'シュラスコ', '串に刺した肉のシュラスコ', 'churrasco, grilled meat on large skewers', 'churrasco skewers']])
_divadd('fdish', 'パン・朝ごはん', [
  ['fd_fruitsando', 'フルーツサンド', '断面がきれいなフルーツサンド', 'a Japanese fruit sandwich with a neat cross-section', 'fruit sandwich'],
  ['fd_onigirazu', 'おにぎらず', '具が見えるおにぎらず', 'onigirazu rice sandwiches showing the filling', 'onigirazu']])
_divadd('fdish', 'ケーキ・洋菓子', [
  ['fd_maritozzo', 'マリトッツォ', 'クリームをはさんだマリトッツォ', 'a maritozzo bun filled with whipped cream', 'maritozzo'],
  ['fd_croffle', 'クロッフル', 'クロワッサン生地のクロッフル', 'a croffle, a croissant pressed in a waffle iron', 'croffle'],
  ['fd_canele', 'カヌレ', '外がかりっとしたカヌレ', 'caneles with a dark caramelized crust', 'canele'],
  ['fd_basque', 'バスクチーズケーキ', '表面を焦がしたバスクチーズケーキ', 'a Basque burnt cheesecake', 'basque burnt cheesecake'],
  ['fd_pistachoco', 'ピスタチオのチョコ', 'ピスタチオクリームとカダイフ入りのチョコ', 'a chocolate bar filled with pistachio cream and crispy kataifi', 'pistachio kataifi chocolate'],
  ['fd_gelato', 'ジェラート', 'カップに盛ったジェラート', 'scoops of gelato in a cup', 'gelato'],
  ['fd_churros', 'チュロス', '砂糖をまぶしたチュロス', 'sugar-dusted churros', 'churros'],
  ['fd_taiwancake', '台湾カステラ', 'ふわふわの台湾カステラ', 'a fluffy jiggly Taiwanese castella cake', 'taiwanese castella']])
_divadd('fdish', '和菓子', [
  ['fd_mitarashi', 'みたらし団子', 'みたらし団子', 'mitarashi dango skewers with sweet soy glaze', 'mitarashi dango'],
  ['fd_zenzai', 'ぜんざい', '焼いた餅の入ったぜんざい', 'zenzai, sweet red bean soup with toasted mochi', 'zenzai'],
  ['fd_ichigoame', 'いちご飴', 'つやつやのいちご飴', 'glossy candied strawberries on a stick', 'candied strawberries']])
_divadd('fdish', '飲み物', [
  ['fd_chai', 'チャイ', 'スパイスのきいたチャイ', 'a cup of spiced chai', 'masala chai'], ['fd_cocoa', 'ココア', 'マシュマロをのせたココア', 'hot cocoa topped with marshmallows', 'hot cocoa'],
  ['fd_hojicha', 'ほうじ茶ラテ', 'ほうじ茶ラテ', 'a hojicha roasted green tea latte', 'hojicha latte'], ['fd_espresso', 'エスプレッソ', '小さなカップのエスプレッソ', 'an espresso in a small cup', 'espresso'],
  ['fd_milktea', 'ミルクティー', 'あたたかいミルクティー', 'a cup of hot milk tea', 'milk tea'], ['fd_cola', 'コーラ', '氷の入ったコーラ', 'a glass of cola with ice', 'cola'],
  ['fd_ramune', 'ラムネ', 'ビー玉入りのびんのラムネ', 'a bottle of ramune soda with a glass marble', 'ramune soda'], ['fd_amazake', '甘酒', 'あたたかい甘酒', 'a cup of warm amazake', 'amazake']])
_divadd('fdish', 'お酒', [
  ['fd_craftbeer', 'クラフトビール', '色のちがうクラフトビールの飲みくらべ', 'a flight of craft beers in different colors', 'craft beer flight'],
  ['fd_umeshu', '梅酒', '氷の入った梅酒', 'umeshu plum wine on the rocks', 'umeshu']])
_ext('hand', [
  ['hd_fheart', '指ハート', '指でハートを作っている', 'making a small finger heart', 'finger heart'],
  ['hd_cover', '口元に手', '笑いながら口元に手をそえている', 'covering the mouth with a hand while laughing', 'hand over mouth laughing'],
  ['hd_ear', '髪を耳にかける', '髪を耳にかけている', 'tucking hair behind the ear', 'tucking hair behind ear'],
  ['hd_glasses', 'めがねにふれる', 'めがねのふちに指をそえている', 'touching the frame of the glasses', 'touching glasses'],
  ['hd_hat', '帽子のつばにふれる', '帽子のつばに手をそえている', 'touching the brim of the hat', 'touching hat brim'],
  ['hd_tie', 'ネクタイを直す', 'ネクタイを直している', 'adjusting the necktie', 'adjusting necktie'],
  ['hd_pray', '顔の前で手を合わせる', '顔の前で手を合わせている', 'hands pressed together in front of the face', 'hands together'],
  ['hd_shh', 'しーっ（人さし指を口に）', '人さし指を口にあてている', 'a finger to the lips in a shh gesture', 'finger on lips'],
  ['hd_beckon', '手招き', '片手で手招きしている', 'beckoning with one hand', 'beckoning'],
  ['hd_ok', 'OK サイン', '指で OK サインをしている', 'making an OK hand sign', 'ok sign'],
  ['hd_frame', '指でフレーム', '両手の指で四角いフレームを作っている', 'framing the view with the fingers of both hands', 'finger frame'],
  ['hd_cupcheeks', '両手でほおを包む', '両手でほおを包んでいる', 'cupping the cheeks with both hands', 'hands on cheeks']])
_ext('expr', [
  ['e_bashful', '照れ笑い', '照れたように笑う', 'a bashful smile', 'bashful smile'], ['e_smug', 'ドヤ顔', '得意そうなドヤ顔', 'a smug, self-satisfied look', 'smug face'],
  ['e_dreamy', 'うっとり', 'うっとりした表情', 'a dreamy, enchanted expression', 'dreamy expression'], ['e_vacant', 'ぼんやり', 'ぼんやりした表情', 'a vacant, absent-minded look', 'absent-minded'],
  ['e_satisfied', '満足げ', '満足そうな表情', 'a satisfied expression', 'satisfied'], ['e_wistful', '切ない', '切ない表情', 'a wistful, bittersweet expression', 'wistful'],
  ['e_tongue', '舌を少し出す', 'いたずらっぽく舌を少し出す', 'playfully sticking out the tip of the tongue', 'tongue out playful'],
  ['e_crinkle', 'くしゃっと笑う', '目を細めてくしゃっと笑う', 'a scrunched-up laugh with crinkled eyes', 'crinkled eyes laugh'],
  ['e_eyesclosed', '目を閉じて', '目を閉じて、おだやかな表情', 'eyes gently closed with a calm expression', 'eyes closed calm'],
  ['e_nostalgic', 'なつかしそう', 'なつかしそうな表情', 'a nostalgic expression', 'nostalgic']])
_divadd('pose', '立つ', [['p_tiptoe', '背伸び', 'つま先で背伸びしている', 'standing on tiptoe', 'on tiptoe'], ['p_spread', '両手を広げる', '両手を大きく広げている', 'spreading both arms wide', 'arms spread wide'],
  ['p_railing', '手すりにもたれる', '手すりにもたれている', 'leaning on a railing', 'leaning on railing']])
_divadd('pose', '座る・くつろぐ', [['p_seiza', '正座', '正座している', 'sitting formally in seiza', 'seiza'], ['p_crossleg', 'あぐら', 'あぐらをかいて座っている', 'sitting cross-legged on the floor', 'sitting cross-legged'],
  ['p_chinrest', 'ほおづえ', 'テーブルでほおづえをついている', 'resting the chin on a hand at a table', 'chin resting on hand'], ['p_grass', '芝生に寝転ぶ', '芝生に寝転んで空を見ている', 'lying on the grass looking up at the sky', 'lying on grass']])
_divadd('job', '教育・文化・表現', [
  ['jb_hairmake', 'ヘアメイク', 'メイク道具のベルトをつけたヘアメイク', 'a hair and makeup artist with a makeup tool belt', 'hair and makeup artist'], ['jb_actor', '俳優', '台本を手にした俳優', 'an actor holding a script', 'actor'],
  ['jb_comedian', 'お笑い芸人', 'センターマイクの前に立つお笑い芸人', 'a comedian standing at a stand microphone', 'comedian'], ['jb_talentmgr', '芸能マネージャー', 'スーツでスケジュール帳を持つ芸能マネージャー', 'a talent manager in a suit holding a schedule book', 'talent manager'],
  ['jb_streamer', '配信者', 'ヘッドセットをつけた配信者', 'a live streamer wearing a headset', 'live streamer'], ['jb_vdirector', '映像ディレクター', 'モニターを見る映像ディレクター', 'a video director checking a monitor', 'video director'],
  ['jb_lighting', '照明スタッフ', '黒い作業着の照明スタッフ', 'a lighting technician in black work clothes', 'lighting technician'], ['jb_soundeng', '音響スタッフ', 'ヘッドホンでミキサーをあつかう音響スタッフ', 'a sound engineer at a mixing console wearing headphones', 'sound engineer']])
_G['scene']['t'] = '場面（こんな場面）'
IMG_ALIAS.update({'sc_press': '会見 フラッシュ 芸能', 'sc_magazine': '撮影 雑誌 モデル 表紙', 'sc_redcarpet': '芸能 映画 プレミア', 'sc_tvstudio': 'テレビ 収録 芸能',
  'sc_merch': '推し活 グッズ 物販', 'sc_oshibday': '推し活 推し 誕生日', 'sc_ensei': '推し活 遠征', 'sc_fanmeet': '推し活 ファンミ 芸能', 'sc_signing': '芸能 サイン',
  'fd_malatang': 'マーラータン まーらーたん', 'fd_tteok': 'トッポギ', 'fd_pistachoco': 'ドバイ チョコ ピスタチオ', 'hd_fheart': 'ハート 指', 'hd_shh': 'しー 内緒', 'e_smug': 'どや', 'p_seiza': 'せいざ'})

# =====================================================================
# 第11版（2026-12-31 夜）：見る人・見やすさの配慮・色の指定・髪の動き・動画のカットのつなぎと画面の文字・用途のおすすめ
# =====================================================================
_new(dict(k='aud', t='見る人', one=True, sec='qual', own=True, jp='見る人は、', ep='Audience', rnd=False,
  note='だれに見せるかを決めると、分かりやすさや印象を合わせやすくなります。', opts=[
  ['au_general', '一般の人', 'だれでも（だれが見ても分かりやすく）', 'clear and easy to understand for a general audience', 'clear for general audience'],
  ['au_family', '子どもや家族', '子どもや家族（分かりやすく、やさしい印象に）', 'friendly and easy to understand for children and families', 'family friendly'],
  ['au_senior', '年配の人', '年配の人（形や文字をはっきりさせ、見やすく）', 'easy to see for older viewers, with clear shapes and text', 'easy to see for seniors'],
  ['au_young', '若い人（SNS）', 'SNS で見る若い人（目を引く、今っぽい印象に）', 'trendy and eye-catching for young social media users', 'trendy, eye-catching'],
  ['au_biz', '仕事の相手', '仕事の相手（信頼できる、落ち着いた印象に）', 'trustworthy and professional for business audiences', 'professional, trustworthy'],
  ['au_staff', '社内の人', '社内の人（親しみやすく、分かりやすく）', 'approachable and clear for colleagues inside the company', 'approachable, clear'],
  ['au_customer', 'お客さま', 'お客さま（明るく、親しみやすい印象に）', 'bright and welcoming for customers', 'bright, welcoming'],
  ['au_newbie', '学びはじめの人', '学びはじめの人（要素をしぼって、分かりやすく）', 'simple and focused for beginners who are learning', 'simple for beginners'],
  ['au_expert', '専門の人', '専門の人（正確で、くわしく）', 'precise and detailed for expert viewers', 'precise, detailed'],
  ['au_global', '海外の人', '海外の人（特定の文化に寄りすぎず、だれにでも伝わるように）', 'universally understandable for international viewers, without culture-specific references', 'universal, international']]))
_insert_after('use', 'purpose', ['aud'])
_new(dict(k='access', t='見やすさの配慮', sec='qual', own=True, jp='見やすさの配慮は、', ep='Readability', rnd=False,
  note='資料・ポスター・図解・広告で、多くの人に伝わるようにします。', opts=[
  ['ax_cvd', '色覚に配慮', '色の見え方がちがう人にも区別できる配色', 'a color-blind-friendly palette that stays distinguishable', 'colorblind friendly palette'],
  ['ax_nocolor', '色だけにたよらない', '色だけでなく形や記号でも区別できる見せ方', 'differences shown by shape and symbols, not by color alone', 'shape coded, not color only'],
  ['ax_contrast', 'くっきり見せる', '主役と背景の明るさの差がはっきりした見せ方', 'strong contrast between the subject and the background', 'high contrast'],
  ['ax_simple', '要素を少なく', 'ひと目で分かる少ない要素', 'few elements, understandable at a glance', 'minimal elements'],
  ['ax_small', '小さく表示しても分かる', '小さく表示しても分かる形', 'still readable when displayed at a small size', 'readable at small size'],
  ['ax_bigtext', '文字は大きく少なく', '大きく少ない文字', 'large and minimal text', 'large minimal text'],
  ['ax_calm', '目にやさしく', 'まぶしすぎない目にやさしい色', 'soft colors that are easy on the eyes', 'easy on the eyes']]))
_insert_after('fin', 'textpos', ['access'])
_new(dict(k='brandcol', t='使う色の指定（自由に）', sec='color', own=True, jp='色の指定は、', ep='Color specification', free='例：#1E88E5 の青と白を中心に（会社の色など）'))
_insert_after('fin', 'tone', ['brandcol'])
_new(dict(k='hmove', t='髪の動き', one=True, on=P, sec='hair', kp='hair', own=True, jp='髪は、', hl='動き', ep='Hair movement', opts=[
  ['hm_wind', '風になびく', '風になびいている', 'blowing in the wind', 'hair blowing in wind'], ['hm_flow', 'ふわっと広がる', 'ふわっと広がっている', 'flowing out softly with movement', 'flowing hair'],
  ['hm_still', 'きちんと整える', 'きちんと整って動きがない', 'neatly styled and still', 'neat hair'], ['hm_face', '顔に少しかかる', '少し顔にかかっている', 'a few strands falling across the face', 'strands across face'],
  ['hm_loose', 'おくれ毛を少し', 'まとめた髪から少しおくれ毛が出ている', 'a few loose strands escaping from the tied hair', 'loose strands'],
  ['hm_turn', '振り向いて舞う', '振り向いた勢いで舞っている', 'swirling as the person turns', 'hair swirling']]))
_insert_after('hair', 'htex', ['hmove'])
VID.append(dict(k='vtrans', t='カットのつなぎ', one=True, note='2カット以上や、カット割りのときに使います。', opts=[
  ['tr_cut', 'そのままつなぐ', 'カットとカットは、そのままつなぐ', 'Shots are joined with simple straight cuts.'],
  ['tr_cross', '重ねてつなぐ（クロスフェード）', 'カットとカットは、ゆっくり重ねてつなぐ（クロスフェード）', 'Shots blend together with soft crossfades.'],
  ['tr_white', '白く光ってつなぐ', 'カットの間は、白く光ってつなぐ', 'Shots are joined with a bright white flash transition.'],
  ['tr_black', '暗転してつなぐ', 'カットの間は、いちど暗くしてつなぐ', 'Shots are joined with a fade through black.'],
  ['tr_match', '形や動きでつなぐ（マッチカット）', 'カットの間は、同じ形や動きでつなぐ（マッチカット）', 'Shots are joined with match cuts on matching shapes or motion.'],
  ['tr_whip', 'すばやく振ってつなぐ', 'カットの間は、カメラをすばやく振ってつなぐ', 'Shots are joined with fast whip-pan transitions.'],
  ['tr_zoom', 'ズームでつなぐ', 'カットの間は、ズームしながらつなぐ', 'Shots are joined with zoom transitions.'],
  ['tr_wipe', '横にすべらせる（ワイプ）', 'カットの間は、画面を横にすべらせてつなぐ（ワイプ）', 'Shots are joined with sideways wipe transitions.']]))
_V['vtrans'] = VID[-1]
VID_STEPS[2][2].insert(VID_STEPS[2][2].index('vcut') + 1, 'vtrans')
VID.append(dict(k='vtelop', t='画面の文字', one=True, note='動画の中の文字はくずれやすいです。正確な文字は、あとで編集で入れるのが確実です。', opts=[
  ['tl_none', '入れない（あとで入れる）', '画面に文字は入れない（文字はあとで編集で入れる）', 'No on-screen text; captions will be added later in editing.'],
  ['tl_space', '文字の余白を空ける', '最後の数秒は、文字を入れる余白を空けておく', 'Leave clear empty space for text in the final seconds.'],
  ['tl_sub', '下に短い字幕', '画面の下に、短い字幕を入れる', 'Short subtitles at the bottom of the frame.'],
  ['tl_title', 'はじめにタイトル', 'はじめに大きなタイトルを入れる', 'A large title card at the beginning.'],
  ['tl_logo', '最後にロゴの場面', '最後は、ロゴを入れる場面で終える', 'End on a clean shot with space for a logo.']]))
_V['vtelop'] = VID[-1]
VID_STEPS[5][2].insert(VID_STEPS[5][2].index('vextra'), 'vtelop')
IMG_ALIAS.update({'ax_cvd': '色覚 ユニバーサル カラーユニバーサル', 'ax_contrast': 'コントラスト', 'au_young': 'ターゲット 若者', 'au_biz': 'ターゲット ビジネス', 'hm_wind': 'なびく 風',
  'tr_cross': 'トランジション フェード', 'tl_sub': 'テロップ 字幕', 'tl_none': 'テロップ 字幕'})
# 用途のおすすめ（用途を選ぶと、まだ決めていない所に入れられる）
IMG_PUREC = {
  'pu_thumb': dict(ar='a169', pos='ps_side', aud='au_young', access=['ax_contrast', 'ax_small']), 'pu_ad': dict(pos='ps_side', aud='au_customer', access=['ax_small', 'ax_contrast']),
  'pu_post': dict(ar='a45', aud='au_young'), 'pu_story': dict(ar='a916', pos='ps_top', aud='au_young'), 'pu_slide': dict(ar='a169', pos='ps_side', aud='au_staff', access=['ax_simple']),
  'pu_doc': dict(ar='a43', aud='au_newbie', access=['ax_simple', 'ax_cvd', 'ax_nocolor']), 'pu_teach': dict(ar='a43', aud='au_newbie', access=['ax_simple', 'ax_cvd']),
  'pu_safety': dict(ar='a23', aud='au_general', access=['ax_bigtext', 'ax_contrast', 'ax_cvd']), 'pu_recruit': dict(ar='a169', aud='au_young'), 'pu_web': dict(ar='a169', pos='ps_side', aud='au_customer'),
  'pu_event': dict(ar='a23', pos='ps_top', aud='au_general'), 'pu_menu': dict(ar='a43', aud='au_customer'), 'pu_icon': dict(ar='a11', access=['ax_small', 'ax_simple']),
  'pu_wall': dict(ar='a916'), 'pu_pcwall': dict(ar='a169'), 'pu_blog': dict(ar='a169', pos='ps_side'), 'pu_nenga': dict(ar='a23'), 'pu_cover': dict(ar='a23', pos='ps_top'),
  'pu_clinic': dict(aud='au_senior', access=['ax_calm', 'ax_bigtext', 'ax_cvd']), 'pu_press': dict(ar='a169', aud='au_biz'), 'pu_profile': dict(ar='a11', aud='au_biz'),
  'pu_logo': dict(ar='a11', access=['ax_small', 'ax_simple']), 'pu_sticker': dict(ar='a11', access=['ax_small']), 'pu_onlinebg': dict(ar='a169', aud='au_biz'),
  'pu_expo': dict(ar='a169', aud='au_biz', access=['ax_bigtext', 'ax_contrast']), 'pu_pop': dict(ar='a34', aud='au_customer', access=['ax_bigtext', 'ax_contrast']),
  'pu_news': dict(ar='a169', aud='au_staff'), 'pu_report': dict(ar='a34', aud='au_biz', access=['ax_simple']), 'pu_product': dict(ar='a11', aud='au_customer'),
  'pu_tour': dict(ar='a23', aud='au_global'), 'pu_app': dict(ar='a11', access=['ax_simple', 'ax_small']), 'pu_book': dict(ar='a43', aud='au_family'), 'pu_goods': dict(ar='a11', access=['ax_simple'])}

# =====================================================================
# 第12版：カメラの角度・写る範囲・構図・撮り方の工夫・漫画とアニメの演出（画像と動画）
# 言葉は、よく知られた撮影と映像の技法を、このツールの言い方で書いたもの
# =====================================================================
_ext('angle', [
  ['v_highs', '高い所から見下ろす（俯瞰）', 'カメラは高い位置から、大きく見下ろす（俯瞰）', 'from a high vantage point looking steeply down', 'from above, high angle'],
  ['v_below', '真下から見上げる', 'カメラは真下近くから、大きく見上げる', 'from almost directly below, looking steeply up', 'from below, extreme low angle'],
  ['v_birds', '空から（鳥の目）', 'カメラは空の高い所から、まわりの景色ごと見下ろす', "from a high aerial bird's-eye view that takes in the surroundings", "aerial view, bird's-eye view"]])
_order('angle', [('高さ', ['v_eye', 'v_high', 'v_highs', 'v_top', 'v_birds', 'v_low', 'v_below', 'v_ground']), ('向きと視点', ['v_side', 'v_ots', 'v_pov', 'v_dutch'])])
_G['angle']['note'] = '上からは小さく親しみやすく、下からは大きく力強く見えます。ななめに傾けると、不安定さや動きが出ます。人物の向きは「表情・ポーズ」の「体の向き」で選べます。'
_ext('facing', [['fc_34b', 'ななめ後ろ', '体はななめ後ろを向き、顔の輪郭が少し見える', 'turned away at a three-quarter back angle, with the face partly visible', 'from behind, three-quarter back view']])
_place('facing', 'fc_34b', 'fc_back')
_ext('shot', [
  ['c_eyes', '目元だけのアップ', '構図は目元だけを大きく写すアップ', 'an extreme close-up of just the eyes', 'extreme close-up, eyes'],
  ['c_xwide', 'とても引き（景色が主役）', '構図はとても引きで、景色が主役になり、人はごく小さく', 'an extreme wide shot where the landscape dominates and the person is tiny', 'extreme wide shot, tiny figure']])
_place('shot', 'c_eyes', 'c_detail')
_ext('pos', [
  ['ps_tri', '三角構図', '主題が三角形におさまるように置く三角構図', 'a stable triangular composition', 'triangular composition'],
  ['ps_s', 'S字の流れ', '道や川などのS字の流れで、視線を奥へ導く', 'an S-curve composition that guides the eye through the scene', 's-curve composition'],
  ['ps_radial', '放射状（線が中心に集まる）', 'まわりの線が主題に向かって集まる、放射状の構図', 'a radial composition with lines converging on the subject', 'radial composition'],
  ['ps_spiral', '黄金のうず（黄金螺旋）', '黄金のうず（黄金螺旋）にそって主題を置く', 'a golden-spiral composition', 'golden spiral composition'],
  ['ps_odd', '3つなど奇数でまとめる', '物を3つなど奇数でまとめて置く', 'objects arranged in a group of three, an odd number', 'rule of odds'],
  ['ps_layer', '手前・中・奥の3層', '手前・中ほど・奥の3つの層を重ねて、奥行きを出す', 'layered foreground, midground and background for depth', 'layered composition, depth'],
  ['ps_tunnel', 'トンネル（暗い枠の先が明るい）', '暗いトンネルのような枠の先に、明るい主題を置く', 'a dark tunnel-like frame opening onto the bright subject', 'tunnel composition'],
  ['ps_repeat', 'くり返しの模様', '同じ形がくり返す模様を、画面に入れる', 'a repeating pattern across the frame', 'repeating pattern'],
  ['ps_hlow', '地平線を下に（空を広く）', '地平線を画面の下3分の1に置き、空を広くとる', 'the horizon on the lower third, leaving a wide sky', 'low horizon, wide sky'],
  ['ps_hhigh', '地平線を上に（地面を広く）', '地平線を画面の上3分の1に置き、地面を広くとる', 'the horizon on the upper third, showing more of the ground', 'high horizon']])
_order('pos', [('置き方', ['ps_c', 'ps_l', 'ps_r', 'ps_small', 'ps_sym', 'ps_diag', 'ps_tri', 'ps_s', 'ps_radial', 'ps_golden', 'ps_spiral', 'ps_odd']),
  ('奥行きと線', ['ps_frame', 'ps_lead', 'ps_layer', 'ps_tunnel', 'ps_repeat', 'ps_hlow', 'ps_hhigh']), ('文字の余白', ['ps_top', 'ps_bottom', 'ps_side', 'ps_neg'])])
_G['pos']['note'] = 'どこに置くかで、落ち着き・動き・奥行きが変わります。文字を入れるなら「文字の余白」から。'
_new(dict(k='ptech', t='撮り方の工夫', sec='cam', rnd=False, hj='／', note='人物にも、物や風景にも使えます。', opts=[
  ['pt_fgblur', '手前をぼかす（前ボケ）', '手前に物を置いてぼかし、前ボケを入れる', 'soft out-of-focus elements in the foreground, close to the lens', 'foreground bokeh'],
  ['pt_peek', '物かげからのぞく', '物かげから、そっとのぞくように撮る', 'framed as if peeking from behind an object', 'peeking from behind'],
  ['pt_glass', '窓やガラスごし', '窓やガラスごしに撮り、映り込みを少し入れる', 'shot through a window pane, with faint reflections', 'through glass'],
  ['pt_refl', '鏡や水面に映す（反射）', '主題を、鏡や水面やガラスに映った姿で見せる', 'the subject shown as a reflection in a mirror, water or glass', 'reflection'],
  ['pt_puddle', '水たまりに映す', '水たまりに映った姿を、上下さかさに見せる', 'an upside-down reflection in a puddle', 'puddle reflection'],
  ['pt_shadow', '影で見せる', '主題を、地面や壁に落ちた影で見せる', "the subject told through its shadow on the ground or a wall", 'shadow'],
  ['pt_silh', 'シルエット', '明るい背景の前で、主題を黒いシルエットにする', 'the subject as a dark silhouette against a bright background', 'silhouette'],
  ['pt_bokeh', '背景に玉ボケ', '背景の明かりを、丸い玉ボケにする', 'round bokeh highlights from the background lights', 'bokeh lights'],
  ['pt_flare', 'レンズフレア', '光の方から、やわらかいレンズフレアを入れる', 'soft lens flare from the light source', 'lens flare'],
  ['pt_prism', 'プリズムの光', 'レンズの前にプリズムを置き、虹色の光を少し重ねる', 'subtle rainbow light from a prism held near the lens', 'prism effect'],
  ['pt_double', '二重露光', '主題と景色を重ねた、二重露光にする', 'a double exposure blending the subject with a landscape', 'double exposure'],
  ['pt_candid', '気づかないうちに撮ったよう', 'こちらに気づいていない、自然な瞬間をとらえる', 'a candid moment, as if the subject has not noticed the camera', 'candid']]))
_insert_after('cam', 'dof', ['ptech'])
IMG_SECS.insert([x[0] for x in IMG_SECS].index('cam') + 1, ['fx', '', 'Effects', '演出', '。'])
_new(dict(k='mfx', t='漫画・アニメの演出', sec='fx', rnd=False, hj='／', note='アニメや漫画の画風でよく効きます。写真の画風でも、演出として入ります。', opts=[
  ['mf_focus', '集中線', '主役に向かう集中線を入れる', 'manga-style focus lines converging on the subject', 'focus lines'],
  ['mf_speed', 'スピード線', '動きの向きに、スピード線を入れる', 'speed lines along the direction of motion', 'speed lines'],
  ['mf_after', '残像', '動きに残像を重ねて、すばやさを見せる', 'afterimages trailing the movement to show speed', 'afterimage'],
  ['mf_smear', '絵がのびる（スミア）', '速い動きの所を、のばしたようにえがく（スミア）', 'smear-frame stretching on the fastest motion', 'smear frame'],
  ['mf_impact', '衝撃の一枚（インパクトフレーム）', '白と黒の強い線と、反転したような色で、衝撃の瞬間を見せる', 'an impact-frame look with stark black-and-white lines and inverted tones', 'impact frame'],
  ['mf_cutin', '目元のカットイン', '横長のコマに、目元だけを大きく入れる', 'a wide cut-in panel showing only the eyes', 'eye cut-in'],
  ['mf_panel', '漫画のコマ割り', '漫画のように、いくつかのコマに分けて見せる', 'split into several manga-style panels', 'manga panels'],
  ['mf_freeze', '決めの瞬間で止める', '決めポーズの瞬間を、背景に模様を入れて止めたように見せる', 'a freeze-frame on the finishing pose, with a patterned backdrop', 'freeze frame'],
  ['mf_sparkle', 'キラキラ', 'まわりに、小さなきらめきを散らす', 'small sparkles scattered around', 'sparkles'],
  ['mf_flower', '背景に花（少女漫画風）', '背景に花ときらめきを飾る、少女漫画のような演出にする', 'decorative flowers and sparkles in the background, in a classic shoujo-manga way', 'shoujo manga background, flowers'],
  ['mf_glow', '光る輪郭', '主題の輪郭に、光をまとわせる', 'a glowing outline around the subject', 'glowing outline'],
  ['mf_shatter', 'ガラスが割れる', 'ガラスが割れて、かけらが飛び散る演出を入れる', 'shattering glass shards flying across the frame', 'shattered glass'],
  ['mf_tone', 'スクリーントーン', '影や背景を、漫画のスクリーントーンでえがく', 'shading and backgrounds in manga screentone', 'screentone'],
  ['mf_symbol', '漫画の記号（汗・音符など）', '汗マークや音符などの漫画の記号を、少し添える', 'a few manga symbols such as sweat drops or music notes', 'manga symbols']]))
_insert_after('fin', 'post', ['mfx'])
_ext('sheet', [
  ['sh_angle', 'アングルの見比べ', '同じ人物（物）を、正面・やや上から・真上から・やや下から・横から・後ろからの6つの角度で、1枚に並べた見比べにする', 'a comparison sheet showing the same subject from six camera angles (front, slightly above, directly overhead, slightly below, side and behind) on one image', 'camera angle comparison sheet, multiple views'],
  ['sh_shot', '写る範囲の見比べ', '同じ人物（物）を、顔のアップ・胸から上・全身・引きの4つの写る範囲で、1枚に並べた見比べにする', 'a comparison sheet showing the same subject in four framings (close-up, chest-up, full body and wide) on one image', 'shot size comparison sheet'],
  ['sh_light', '光の見比べ', '同じ人物（物）を、朝・昼・夕方・夜の4つの光で、1枚に並べた見比べにする', 'a comparison sheet showing the same subject in four kinds of light (morning, midday, sunset and night) on one image', 'lighting comparison sheet']])
_ext('dtype', [['dt_tech', '技法の見比べ図鑑', '同じ絵柄の人物（物）で技法のちがいを見比べる、図鑑のページ（ラベルつきの小さなコマを並べる）', 'a technique guide page that compares techniques with the same character in small labeled panels', 'technique guide, labeled panels']])
_place('dtype', 'dt_tech', 'dt_zukan')
# ---- 動画 ----
_vext('vangle', [
  ['va_highs', '高い所から（俯瞰）', '高い所から大きく見下ろして', 'from a high vantage point looking steeply down'],
  ['va_below', '真下から見上げる', '真下近くから大きく見上げて', 'from almost directly below, looking steeply up'],
  ['va_birds', '空から（鳥の目）', '空の高い所から見下ろして', "from a high aerial bird's-eye view"]])
_V['vangle']['note'] = '上からは小さく親しみやすく、下からは大きく力強く見えます。'
VID.append(dict(k='vdir', t='撮る向き', one=True, opts=[
  ['vd_front', '正面から', '正面から', 'from the front'], ['vd_34', 'ななめ前から', 'ななめ前から', 'from a three-quarter front angle'],
  ['vd_side', '横から', '真横から', 'from the side, in profile'], ['vd_34b', 'ななめ後ろから', 'ななめ後ろから', 'from a three-quarter back angle'],
  ['vd_back', '後ろから', '後ろから', 'from behind']]))
_V['vdir'] = VID[-1]
VID_STEPS[2][2].insert(VID_STEPS[2][2].index('vangle'), 'vdir')
_vext('vshot', [
  ['vh_eyes', '目元のアップ', '目元だけに寄ったアップで', 'an extreme close-up on the eyes'],
  ['vh_bust', '胸から上', '胸から上のショットで', 'a medium close-up from the chest up'],
  ['vh_knee', 'ひざから上', 'ひざから上のショットで', 'a medium-long shot from the knees up'],
  ['vh_xwide', 'とても引き（景色が主役）', '景色が主役の、とても引いた画で', 'an extreme wide shot where the landscape dominates']])
_vext('vmove', [
  ['vm_pedup', 'ペデスタル（まっすぐ上がる）', 'カメラは向きを変えずに、まっすぐ上へ上がる（ペデスタル）。', 'The camera pedestals straight up without changing its angle.'],
  ['vm_peddown', 'ペデスタル（まっすぐ下がる）', 'カメラは向きを変えずに、まっすぐ下へ下がる（ペデスタル）。', 'The camera pedestals straight down without changing its angle.'],
  ['vm_cranedown', 'クレーン（降りてくる）', 'カメラは高い所から、弧をえがいて降りてくる（クレーン）。', 'The camera cranes down from high above in a smooth arc.'],
  ['vm_zoomout', 'ズームアウト', 'カメラはゆっくりズームアウトして、まわりを見せる。', 'The camera slowly zooms out to reveal the surroundings.'],
  ['vm_crash', '急ズーム（一気に寄る）', 'カメラは一気にズームして、主役に寄る（クラッシュズーム）。', 'A sudden crash zoom punches in on the subject.'],
  ['vm_reveal', '物かげから見せる（リビール）', 'カメラは手前の物かげから横に出て、主役を見せる（リビール）。', 'The camera moves out from behind a foreground object to reveal the subject.'],
  ['vm_through', '物の間を通り抜ける', 'カメラは窓や木々の間を、通り抜けるように進む。', 'The camera moves through a gap, such as a window or the space between trees.'],
  ['vm_slider', 'スライダーで少し動く', 'カメラはスライダーで、ほんの少し横にすべる。', 'The camera glides a short distance sideways on a slider.'],
  ['vm_gimbal', 'なめらかについていく（ジンバル）', 'カメラはジンバルで、被写体になめらかについていく。', 'The camera follows the subject smoothly on a gimbal.'],
  ['vm_topspin', '真上から回る', 'カメラは真上から見下ろしたまま、ゆっくり回る。', 'The camera looks straight down and slowly rotates.']])
_V['vmove']['note'] = 'パン・ティルトはカメラの向きだけ、ドリー・トラック・ペデスタル・クレーンはカメラごと動きます。'
VID.append(dict(k='vfx', t='映像の演出', note='アニメの画風でよく効きます。実写の画風でも、演出として入ります。', opts=[
  ['vf_impact', 'インパクトフレーム', '衝撃の瞬間に、白と黒の強い線の一枚をはさむ（インパクトフレーム）', 'an impact frame of stark black-and-white lines flashes at the moment of impact'],
  ['vf_smear', '絵がのびる（スミア）', '速い動きの瞬間を、のばしたような絵で見せる（スミア）', 'smear frames stretch the fastest motion'],
  ['vf_after', '残像', '動きに残像を重ねて、すばやさを見せる', 'afterimages trail the movement'],
  ['vf_cutin', '目元のカットイン', '一瞬、目元のアップをはさむ', 'a quick cut-in close-up of the eyes'],
  ['vf_silh', 'シルエット', '逆光のシルエットで、形だけを見せる場面を入れる', 'a moment shown as a backlit silhouette'],
  ['vf_split', '画面を分ける（コマ割り）', '画面をいくつかのコマに分けて、同時に見せる', 'the frame splits into several panels shown at once'],
  ['vf_freeze', '決めで止める（フリーズフレーム）', '最後の決めの瞬間で、画面を止める', 'a freeze frame on the final pose'],
  ['vf_ramp', '速くしてから遅く（スピードランプ）', '動きを速めてから、見せ場でゆっくりにする（スピードランプ）', 'speed ramping, with fast motion slowing down at the key moment'],
  ['vf_focus', '集中線', '見せ場で、主役に向かう集中線を入れる', 'focus lines converge on the subject at the key moment'],
  ['vf_speed', 'スピード線', '速い動きに、スピード線を入れる', 'speed lines accompany the fast motion'],
  ['vf_sparkle', 'キラキラ', 'まわりに、小さなきらめきを散らす', 'small sparkles drift around'],
  ['vf_flare', 'レンズフレア', '光の方から、やわらかいレンズフレアを入れる', 'soft lens flares from the light source'],
  ['vf_shake', '画面のゆれ（衝撃）', '衝撃の瞬間に、画面を少しゆらす', 'a brief camera shake at the moment of impact']]))
_V['vfx'] = VID[-1]
VID_STEPS[2][2].insert(VID_STEPS[2][2].index('vtrans') + 1, 'vfx')
_vext('vtrans', [
  ['tr_shatter', 'ガラスが割れて切りかわる', 'カットの間は、画面がガラスのように割れて切りかわる', 'Shots change as the frame shatters like glass.'],
  ['tr_iris', '円でしぼる（アイリス）', 'カットの間は、円がしぼんで閉じ、また開く（アイリス）', 'Shots are joined with an iris wipe that closes and opens in a circle.'],
  ['tr_morph', '形が変わってつなぐ（モーフィング）', 'カットの間は、形がなめらかに変わってつながる（モーフィング）', 'Shots morph smoothly from one shape into the next.']])
IMG_ALIAS.update({'v_highs': '俯瞰 ハイアングル', 'v_below': 'ローアングル あおり ワームアイ', 'v_ground': 'ワームアイ ローアングル', 'v_birds': '鳥瞰 空撮 ドローン', 'v_dutch': 'ダッチアングル',
  'v_pov': 'POV 一人称', 'v_ots': 'オーバーショルダー', 'ps_spiral': '黄金螺旋 フィボナッチ', 'ps_radial': '放射線構図', 'ps_layer': '前景 中景 背景',
  'pt_fgblur': '前ボケ', 'pt_refl': '反射ショット リフレクション', 'mf_impact': 'インパクトフレーム', 'mf_focus': '集中線', 'vf_impact': 'インパクトフレーム', 'vm_pedup': 'ペデスタル', 'vm_crash': 'クラッシュズーム ダイナミックズーム',
  'vd_back': '後ろ姿 背中', 'tr_shatter': 'トランジション ガラス破砕'})
def _vorder(k, ids):
    o = {x[0]: x for x in _V[k]['opts']}; assert set(ids) == set(o), (k, set(ids) ^ set(o)); _V[k]['opts'] = [o[x] for x in ids]
_vorder('vangle', ['va_eye', 'va_high', 'va_highs', 'va_top', 'va_birds', 'va_low', 'va_below', 'va_ground', 'va_dutch'])
_vorder('vshot', ['vh_ecu', 'vh_eyes', 'vh_cu', 'vh_bust', 'vh_med', 'vh_knee', 'vh_full', 'vh_two', 'vh_wide', 'vh_xwide', 'vh_ots', 'vh_pov'])
_vorder('vmove', [x[0] for x in _V['vmove']['opts'] if x[0] not in ('vm_pedup', 'vm_peddown', 'vm_cranedown', 'vm_zoomout', 'vm_crash', 'vm_reveal', 'vm_through', 'vm_slider', 'vm_gimbal', 'vm_topspin')][:0] +
  ['vm_static', 'vm_pan', 'vm_tilt', 'vm_dolly', 'vm_out', 'vm_truck', 'vm_slider', 'vm_pedup', 'vm_peddown', 'vm_follow', 'vm_lead', 'vm_gimbal', 'vm_arc', 'vm_orbit', 'vm_zoom', 'vm_zoomout', 'vm_crash',
   'vm_vertigo', 'vm_crane', 'vm_cranedown', 'vm_topspin', 'vm_drone', 'vm_fpv', 'vm_through', 'vm_reveal', 'vm_hand', 'vm_whip', 'vm_roll'])
# 下からの角度（人物）：真下から・地面すれすれは、スカート・ワンピース・一部の衣装と組み合わせない。人物を下から撮るときは、品のある写り方の文を入れる
LOW_HARD = ['v_below', 'v_ground']
LOW_SOFT = ['v_low']
VLOW = ['va_low', 'va_below', 'va_ground']
LOW_SKIRT = {'bottom': [o[0] for o in _G['bottom']['opts'] if 'スカート' in o[1]], 'dress': [o[0] for o in _G['dress']['opts'] if o[0] not in ('dr_jump', 'dr_set')],
  'wtheme': sorted(set(IMG_CARE) & {o[0] for o in _G['wtheme']['opts']} | {'wt_maid', 'wt_maidmini', 'wt_cheer', 'wt_idol', 'wt_alice', 'wt_waitress', 'wt_princess', 'wt_classic', 'wt_wdress',
    'wt_china', 'wt_flamenco', 'wt_santaf', 'wt_dirndl', 'wt_kilt', 'wt_sp_ballet', 'wt_sp_figure', 'wt_sp_tennis', 'wt_jirai', 'wt_ryosan'})}

# =====================================================================
# 第13版：証明写真・プリクラ風・4カット写真・写真館・宣材写真と、おすすめセットの拡充（画像61・動画14）
# =====================================================================
for _o in _G['shoot']['opts']:
    if _o[0] == 'sp_id': _o[1] = 'プロフィール写真'
_ext('shoot', [
  ['sp_idphoto', '証明写真', '証明写真のように、正面を向いた胸から上を、無地の背景でまっすぐ撮ったように', 'as a formal ID photo: facing straight ahead, head and shoulders, plain backdrop, evenly lit', 'id photo, facing viewer, plain background'],
  ['sp_purikura', 'プリクラ風（プリ機）', 'プリントシール機で撮ったように、明るく、肌をなめらかに整えた写り', 'as a Japanese purikura photo-booth shot, bright and lightly retouched with smooth skin', 'purikura, photo booth'],
  ['sp_4cut', '4カット写真（フォトブース）', '縦長の紙に4コマの写真が並ぶ、フォトブースの写真のように', 'as a photo-booth strip with four frames stacked vertically', 'photo booth strip, four panels'],
  ['sp_photostudio', '写真館の記念写真', '写真館で撮った記念写真のように、背景幕と整った照明で', 'as a formal commemorative portrait taken at a photo studio, with a backdrop and polished lighting', 'formal studio portrait'],
  ['sp_sekizai', '宣材写真', '仕事の宣伝に使う宣材写真のように、明るく清潔に', 'as a polished publicity headshot, bright and clean', 'publicity headshot']])
_place('shoot', 'sp_idphoto', 'sp_id')
_G['shoot']['note'] = '証明写真は、見本・デザイン・練習用です。本人確認や公的な書類（パスポート・運転免許証・マイナンバーカードなど）には使えません。履歴書などに使うときは、本人と分かる自然な写りにし、提出先の決まりに従ってください。'
_ext('bg', [
  ['b_idblue', '水色の無地（証明写真）', '明るい水色の無地の背景', 'a plain light-blue backdrop', 'light blue background'],
  ['b_idwhite', '白の無地（証明写真）', '白の無地の背景', 'a plain white backdrop', 'white background'],
  ['b_idgray', 'グレーの無地（証明写真）', '明るいグレーの無地の背景', 'a plain light-gray backdrop', 'light gray background']])
_place('bg', 'b_idblue', 'b_plain'); _place('bg', 'b_idwhite', 'b_idblue'); _place('bg', 'b_idgray', 'b_idwhite')
_ext('light', [['l_even', '影の出ない均一な光', '顔に影が出ない、均一で正面からの光', 'even, shadow-free frontal lighting', 'even lighting, no harsh shadows']])
_place('light', 'l_even', 'l_studio')
_ext('post', [['po_frame', 'かわいいフレーム', 'ふちに、かわいいフレームの飾りをつけた加工', 'a cute decorative frame border around the photo', 'decorative frame border']])
_ext('fdish', [['fd_tsukimi', '月見団子', '台にのせた白い月見団子とすすき', 'white tsukimi rice dumplings stacked on a wooden stand, with pampas grass', 'tsukimi dango']])
_place('fdish', 'fd_tsukimi', 'fd_mitarashi')
IMG_ALIAS.update({'sp_idphoto': '証明写真 履歴書 就活 パスポート 社員証', 'sp_purikura': 'プリクラ プリ プリントシール', 'sp_4cut': '人生4カット フォトブース 韓国',
  'sp_photostudio': '写真館 記念写真', 'sp_sekizai': '宣材 オーディション', 'b_idblue': '証明写真', 'b_idwhite': '証明写真 パスポート', 'b_idgray': '証明写真', 'l_even': '証明写真 フラット'})
_RE = ['re_skin', 're_asym', 're_glam']
IMG_PRESETS += [
  # ---- 仕事・学び ----
  dict(id='pf_idphoto', c='work', name='証明写真（履歴書・女性）', s=dict(kind='kf', ar='a34', style='s_photo', shoot='sp_idphoto', num='n1', age='g20b', region='rg_jp', build='bd_avg', posture='po_str', hlen='hl_m', harr='ha_low', bang='bg_side', hcol='hc_dbr', makeup=['mk_biz'], wtheme='wt_suit', top=['tp_blouse'], wcol=['wc_nv', 'wc_wh'], expr='e_soft', gaze='gz_cam', facing='fc_front', bg='b_idblue', light='l_even', shot='c_bust', angle='v_eye', lens='z_85', dof='d_deep', pos='ps_c', tone='o_nat', real=_RE + ['re_hair'], avoid=['v_text', 'v_shadow'])),
  dict(id='pm_idphoto', c='work', name='証明写真（履歴書・男性）', s=dict(kind='km', ar='a34', style='s_photo', shoot='sp_idphoto', num='n1', age='g20b', region='rg_jp', build='bd_avg', posture='po_str', hlen='hl_s', hstyle=['hs_side'], bang='bg_short', hcol='hc_bk', beard='be_none', wtheme='wt_suit', top=['tp_shirt'], acc=['ac_tie'], wcol=['wc_nv', 'wc_wh'], expr='e_soft', gaze='gz_cam', facing='fc_front', bg='b_idblue', light='l_even', shot='c_bust', angle='v_eye', lens='z_85', dof='d_deep', pos='ps_c', tone='o_nat', real=_RE, avoid=['v_text', 'v_shadow'])),
  dict(id='pp_passport', c='work', name='パスポート風の写真（白背景・見本）', s=dict(kind='kp', ar='a34', style='s_photo', shoot='sp_idphoto', num='n1', age='g30', region='rg_jp', posture='po_str', hlen='hl_s', hcol='hc_bk', wtheme='wt_smart', wcol=['wc_nv'], expr='e_calm', gaze='gz_cam', facing='fc_front', bg='b_idwhite', light='l_even', shot='c_bust', angle='v_eye', lens='z_85', dof='d_deep', pos='ps_c', tone='o_nat', real=_RE, avoid=['v_text', 'v_shadow'])),
  dict(id='pf_staffid', c='work', name='社員証の写真（女性）', s=dict(kind='kf', purpose='pu_profile', ar='a34', style='s_photo', shoot='sp_idphoto', num='n1', age='g30', region='rg_jp', hlen='hl_bob', hcol='hc_dbr', makeup=['mk_nat'], wtheme='wt_office', wcol=['wc_bg', 'wc_wh'], expr='e_smile', gaze='gz_cam', facing='fc_front', bg='b_idgray', light='l_even', shot='c_bust', angle='v_eye', lens='z_85', dof='d_deep', tone='o_nat', real=_RE, avoid=['v_text'])),
  dict(id='pm_staffid', c='work', name='社員証の写真（男性）', s=dict(kind='km', purpose='pu_profile', ar='a34', style='s_photo', shoot='sp_idphoto', num='n1', age='g40', region='rg_jp', hlen='hl_s', hstyle=['hs_73'], hcol='hc_bk', beard='be_none', glasses='gl_thin', wtheme='wt_bc', wcol=['wc_nv', 'wc_wh'], expr='e_smile', gaze='gz_cam', facing='fc_front', bg='b_idgray', light='l_even', shot='c_bust', angle='v_eye', lens='z_85', dof='d_deep', tone='o_nat', real=_RE, avoid=['v_text'])),
  dict(id='pf_sekizai', c='work', name='宣材写真（女性・スタジオ）', s=dict(kind='kf', purpose='pu_profile', ar='a45', style='s_photo', shoot='sp_sekizai', num='n1', age='g20b', region='rg_jp', hlen='hl_l', hstyle=['hs_wave'], hcol='hc_br', makeup=['mk_nat', 'mk_dewy'], top=['tp_knit'], wcol=['wc_cr'], expr='e_smile', gaze='gz_cam', facing='fc_34', pose='p_stand', bg='b_studio', light='l_butterfly', shot='c_waist', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_high', mood=['m_fresh'], real=['re_skin', 're_asym'])),
  dict(id='pm_sekizai', c='work', name='宣材写真（男性・スタジオ）', s=dict(kind='km', purpose='pu_profile', ar='a45', style='s_photo', shoot='sp_sekizai', num='n1', age='g20b', region='rg_jp', hlen='hl_s', hstyle=['hs_center'], hcol='hc_dbr', top=['tp_shirt'], outer='ot_jacket', wcol=['wc_bk', 'wc_wh'], expr='e_conf', gaze='gz_cam', facing='fc_34', pose='p_stand', bg='b_studio', light='l_studio', shot='c_waist', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_nat', mood=['m_cool'], real=['re_skin', 're_asym'])),
  dict(id='pf_ecmodel', c='work', name='通販の着用写真（白背景・全身・女性）', s=dict(kind='kf', purpose='pu_coord', ar='a45', style='s_photo', shoot='sp_fashion', num='n1', age='g20b', region='rg_jp', build='bd_avg', hlen='hl_m', hcol='hc_dbr', top=['tp_knit'], bottom='bt_wide', shoes='sh_sneak', wcol=['wc_bg', 'wc_wh'], expr='e_calm', gaze='gz_cam', facing='fc_34', pose='p_model', bg='b_studio', light='l_studio', shot='c_full', angle='v_eye', lens='z_50', dof='d_deep', tone='o_nat', real=['re_skin'], avoid=['v_text', 'v_crop'])),
  dict(id='pm_ecmodel', c='work', name='通販の着用写真（白背景・全身・男性）', s=dict(kind='km', purpose='pu_coord', ar='a45', style='s_photo', shoot='sp_fashion', num='n1', age='g20b', region='rg_jp', build='bd_avg', hlen='hl_s', hcol='hc_bk', top=['tp_shirt'], outer='ot_chester', bottom='bt_slacks', shoes='sh_leather', wcol=['wc_gy', 'wc_bk'], expr='e_calm', gaze='gz_cam', facing='fc_34', pose='p_model', bg='b_studio', light='l_studio', shot='c_full', angle='v_eye', lens='z_50', dof='d_deep', tone='o_nat', real=['re_skin'], avoid=['v_text', 'v_crop'])),
  dict(id='pp_team', c='work', name='チームの集合写真（オフィス）', s=dict(kind='kp', purpose='pu_recruit', ar='a169', style='s_photo', num='n5', rel='rl_team', age='g30', region='rg_mix', wtheme='wt_bc', expr='e_smile', gaze='gz_cam', pose='p_stand', bg='b_office', light='l_win', shot='c_full', angle='v_eye', lens='z_35', dof='d_f8', pos='ps_c', tone='o_nat', mood=['m_bright'], real=['re_asym'], avoid=['v_text', 'v_extra', 'v_dist'])),
  dict(id='pm_speaker', c='work', name='講演する男性（セミナー）', s=dict(kind='km', purpose='pu_event', ar='a169', style='s_photo', num='n1', age='g50', region='rg_jp', hlen='hl_s', hcol='hc_gr', wtheme='wt_suit', scene='sc_present', item=['i_mic'], expr='e_conf', gaze='gz_far', pose='p_explain', hand=['hd_open'], bg='b_stage', light='l_spot', shot='c_waist', angle='v_low', lens='z_85', dof='d_bokeh', pos='ps_r', tone='o_cool', mood=['m_pro'], real=['re_hand', 're_skin'], avoid=['v_text'])),
  dict(id='pd_goodbad', c='work', name='研修の「よい例・わるい例」（図解）', s=dict(kind='kdiag', purpose='pu_teach', ar='a169', style='s_flat', dtype='dt_cmp', dcol='dc_2', dline='dl_round', dtext='dx_label', tone='o_nat', mood=['m_clean']), f={'what': '名刺の渡し方の、よい例（左）とわるい例（右）'}),
  dict(id='pf_dh', c='work', name='歯科医院の案内（歯科衛生士）', s=dict(kind='kf', purpose='pu_clinic', ar='a169', style='s_photo', num='n1', age='g30', region='rg_jp', hlen='hl_m', harr='ha_low', hcol='hc_dbr', makeup=['mk_light'], job='jb_dh', expr='e_welcome', gaze='gz_cam', pose='p_guide', bg='b_hosp', light='l_soft', shot='c_waist', angle='v_eye', lens='z_50', dof='d_bokeh', tone='o_high', mood=['m_clean', 'm_calm'], real=['re_skin', 're_hand'], avoid=['v_text'])),
  dict(id='pf_callc', c='work', name='コールセンターで応対する女性', s=dict(kind='kf', purpose='pu_recruit', ar='a169', style='s_photo', num='n1', age='g30', region='rg_jp', hlen='hl_bob', hcol='hc_dbr', job='jb_call', acc=['ac_head'], expr='e_smile', gaze='gz_side', pose='p_headset', bg='b_office', light='l_win', shot='c_waist', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_nat', mood=['m_bright'], real=['re_skin'], avoid=['v_text'])),
  dict(id='pf_course', c='work', name='オンライン講座のサムネイル', s=dict(kind='kf', purpose='pu_thumb', ar='a169', style='s_photo', num='n1', age='g30', region='rg_jp', hlen='hl_m', hcol='hc_br', wtheme='wt_office', expr='e_genki', gaze='gz_cam', pose='p_explain', hand=['hd_open'], bg='b_homeoffice', light='l_ring', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', pos='ps_r', tone='o_vivid', mood=['m_bright', 'm_energy'], font='ft_goth', textcol='tc_outline', textpos='tp_tl'), f={'text': 'はじめての AI 講座'}),
  # ---- 暮らし・SNS ----
  dict(id='pf_puri2', c='life', name='プリクラ風（友だち2人）', s=dict(kind='kf', purpose='pu_memory', ar='a34', style='s_photo', shoot='sp_purikura', num='n2', rel='rl_friend', age='g20a', region='rg_jp', hlen='hl_l', hstyle=['hs_yuru'], bang='bg_see', hcol='hc_br', makeup=['mk_pinkt', 'mk_aegyo', 'mk_cheek'], wtheme='wt_korean', expr='e_smile', gaze='gz_cam', hand=['hd_dpeace'], bg='b_photobooth', light='l_booth', shot='c_bust', angle='v_high', lens='z_35', dof='d_deep', post=['po_doodle', 'po_sticker', 'po_date', 'po_frame', 'po_soft'], tone='o_pastel', mood=['m_cute', 'm_fun'])),
  dict(id='pf_puri1', c='life', name='プリクラ風（1人・ふんわり）', s=dict(kind='kf', purpose='pu_icon', ar='a34', style='s_photo', shoot='sp_purikura', num='n1', age='g20a', region='rg_jp', hlen='hl_m', harr='ha_half', bang='bg_see', hcol='hc_br', makeup=['mk_pinkt', 'mk_aegyo', 'mk_cheek'], wtheme='wt_ryosan', expr='e_soft', gaze='gz_cam', hand=['hd_cupcheeks'], bg='b_photobooth', light='l_booth', shot='c_bust', angle='v_high', lens='z_35', dof='d_deep', post=['po_doodle', 'po_frame', 'po_soft'], tone='o_pastel', mood=['m_cute', 'm_dreamy'])),
  dict(id='pm_puri2', c='life', name='プリクラ風（男性2人）', s=dict(kind='km', purpose='pu_memory', ar='a34', style='s_photo', shoot='sp_purikura', num='n2', rel='rl_friend', age='g20a', region='rg_jp', hlen='hl_s', hstyle=['hs_center'], hcol='hc_dbr', wtheme='wt_street', expr='e_laugh', gaze='gz_cam', hand=['hd_peace'], bg='b_photobooth', light='l_booth', shot='c_bust', angle='v_high', lens='z_35', dof='d_deep', post=['po_doodle', 'po_sticker', 'po_date'], tone='o_vivid', mood=['m_fun', 'm_cool'])),
  dict(id='pp_puric', c='life', name='プリクラ風（カップル）', s=dict(kind='kp', purpose='pu_memory', ar='a34', style='s_photo', shoot='sp_purikura', num='n2', rel='rl_couple', age='g20b', region='rg_jp', wtheme='wt_casual', expr='e_smile', gaze='gz_cam', hand=['hd_fheart'], bg='b_photobooth', light='l_booth', shot='c_bust', angle='v_high', lens='z_35', dof='d_deep', post=['po_doodle', 'po_date', 'po_frame'], tone='o_pastel', mood=['m_romance', 'm_cute'])),
  dict(id='pf_4cut', c='life', name='4カット写真（友だち・フォトブース）', s=dict(kind='kf', purpose='pu_memory', ar='a916', style='s_photo', shoot='sp_4cut', num='n2', rel='rl_friend', age='g20a', region='rg_jp', wtheme='wt_korean', expr='e_laugh', gaze='gz_cam', hand=['hd_peace'], bg='b_photobooth', light='l_booth', shot='c_bust', angle='v_eye', lens='z_35', dof='d_deep', post=['po_date', 'po_border'], tone='o_nat', mood=['m_fun'])),
  dict(id='pp_4cutc', c='life', name='4カット写真（カップル）', s=dict(kind='kp', purpose='pu_memory', ar='a916', style='s_photo', shoot='sp_4cut', num='n2', rel='rl_couple', age='g20b', region='rg_jp', wtheme='wt_smart', expr='e_smile', gaze='gz_cam', hand=['hd_fheart'], bg='b_photobooth', light='l_booth', shot='c_bust', angle='v_eye', lens='z_35', dof='d_deep', post=['po_date', 'po_border'], tone='o_film', mood=['m_romance'])),
  dict(id='pf_shootpark', c='life', name='ポートレートの撮影会（公園・夕方）', s=dict(kind='kf', purpose='pu_post', ar='a23', style='s_photo', scene='sc_photoshoot', num='n1', age='g20b', region='rg_jp', hlen='hl_l', hstyle=['hs_wave'], hcol='hc_br', makeup=['mk_nat', 'mk_dewy'], dress='dr_long', wcol=['wc_wh'], expr='e_soft', gaze='gz_cam', pose='p_lookback', bg='b_park', time='t_gold', light='l_back', shot='c_waist', angle='v_eye', lens='z_85', dof='d_f14', ptech=['pt_fgblur'], tone='o_warm', mood=['m_dreamy'], real=['re_skin'])),
  dict(id='pf_shootstudio', c='life', name='スタジオの撮影会（クラシカルな衣装）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_studio', scene='sc_photoshoot', num='n1', age='g20b', region='rg_jp', hlen='hl_l', harr='ha_half', hcol='hc_bk', wtheme='wt_classic', expr='e_elegant', gaze='gz_cam', pose='p_sit', bg='b_mansion', light='l_win', shot='c_knee', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_muted', mood=['m_elegant'], real=['re_skin'])),
  dict(id='pm_shootcity', c='life', name='ポートレートの撮影会（男性・夜の街）', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', scene='sc_photoshoot', num='n1', age='g20b', region='rg_jp', hlen='hl_s', hstyle=['hs_center'], hcol='hc_bk', top=['tp_turtle'], outer='ot_mods', wcol=['wc_bk'], expr='e_cool', gaze='gz_side', pose='p_lean', bg='b_alley', time='t_blue', light='l_neon', shot='c_waist', angle='v_eye', lens='z_50', dof='d_f14', ptech=['pt_bokeh'], tone='o_teal', mood=['m_cool'], real=['re_skin'])),
  dict(id='pf_cafe2', c='life', name='友だちとカフェ（2人）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', scene='sc_cafe', num='n2', rel='rl_friend', age='g20b', region='rg_jp', wtheme='wt_fem', item=['i_cup'], expr='e_laugh', gaze='gz_other', pose='p_sit', bg='b_kcafe', light='l_win', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', tone='o_high', mood=['m_cozy', 'm_fun'], real=['re_skin'])),
  dict(id='pf_oshibday', c='life', name='推しの誕生日を祝う（部屋で）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', scene='sc_oshibday', num='n1', age='g20b', region='rg_jp', wtheme='wt_ryosan', wcol=['wc_pk'], item=['i_plush', 'i_cake'], expr='e_delight', gaze='gz_cam', bg='b_pinkroom', light='l_fairy', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', tone='o_pastel', mood=['m_cute', 'm_festive'])),
  dict(id='pf_gym', c='life', name='ジムで筋トレ（女性）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', scene='sc_gym', num='n1', age='g30', region='rg_jp', build='bd_toned', hlen='hl_m', harr='ha_pony', wtheme='wt_sport', item=['i_dumbbell'], expr='e_determined', gaze='gz_far', bg='b_gym', light='l_win', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', tone='o_cool', mood=['m_energy'], real=['re_skin'])),
  dict(id='pm_gym', c='life', name='ジムで筋トレ（男性）', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', scene='sc_gym', num='n1', age='g30', region='rg_jp', build='bd_toned', hlen='hl_vs', wtheme='wt_sport', item=['i_dumbbell'], expr='e_determined', gaze='gz_far', bg='b_gym', light='l_win', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', tone='o_cool', mood=['m_energy'], real=['re_skin'])),
  dict(id='pf_solotrip', c='life', name='一人旅（駅のホーム・ななめ後ろ）', s=dict(kind='kf', purpose='pu_blog', ar='a32', style='s_photo', scene='sc_travel', num='n1', age='g20b', region='rg_jp', hlen='hl_m', hcol='hc_dbr', outer='ot_trench', wcol=['wc_bg'], item=['i_suitcase'], facing='fc_34b', gaze='gz_far', pose='p_stand', bg='b_station', time='t_morn', light='l_soft', shot='c_full', angle='v_eye', lens='z_35', pos='ps_l', tone='o_film', mood=['m_quiet'])),
  dict(id='pp_nightdate', c='life', name='夜景を見るふたり（後ろ姿）', s=dict(kind='kp', purpose='pu_post', ar='a45', style='s_photo', scene='sc_nightview', num='n2', rel='rl_couple', age='g30', region='rg_jp', facing='fc_back', bg='b_observ', time='t_night', light='l_mix', shot='c_full', angle='v_eye', lens='z_35', pos='ps_c', ptech=['pt_bokeh'], tone='o_moody', mood=['m_romance'])),
  dict(id='pf_dogwalk', c='life', name='朝の犬の散歩', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', scene='sc_dogwalk', num='n1', age='g30', region='rg_jp', wtheme='wt_casual', item=['i_leash'], expr='e_smile', gaze='gz_down', pose='p_walk', bg='b_park', time='t_morn', light='l_soft', shot='c_full', angle='v_eye', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_fresh'])),
  dict(id='pm_cookclass', c='life', name='料理教室で学ぶ男性', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', scene='sc_cookclass', num='n1', age='g40', region='rg_jp', acc=['ac_apron'], expr='e_focus', gaze='gz_hand', pose='p_cook', bg='b_kitchen', light='l_win', shot='c_waist', angle='v_eye', lens='z_50', dof='d_bokeh', tone='o_warm', mood=['m_fun'], real=['re_hand'])),
  dict(id='pf_snsprof', c='life', name='SNS のプロフィール写真（自然な笑顔・女性）', s=dict(kind='kf', purpose='pu_icon', ar='a11', style='s_photo', shoot='sp_id', num='n1', age='g30', region='rg_jp', hlen='hl_bob', hcol='hc_dbr', top=['tp_knit'], wcol=['wc_cr'], expr='e_smile', gaze='gz_cam', facing='fc_34', bg='b_cafe', light='l_win', shot='c_bust', angle='v_eye', lens='z_85', dof='d_f14', tone='o_nat', mood=['m_warm'], real=_RE)),
  dict(id='pm_snsprof', c='life', name='SNS のプロフィール写真（自然な笑顔・男性）', s=dict(kind='km', purpose='pu_icon', ar='a11', style='s_photo', shoot='sp_id', num='n1', age='g30', region='rg_jp', hlen='hl_s', hcol='hc_bk', top=['tp_shirt'], wcol=['wc_bl'], expr='e_smile', gaze='gz_cam', facing='fc_34', bg='b_park', light='l_soft', shot='c_bust', angle='v_eye', lens='z_85', dof='d_f14', tone='o_nat', mood=['m_warm'], real=_RE)),
  dict(id='pm_snowboard', c='life', name='雪山のスノーボード', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_sport', scene='sc_ski', num='n1', age='g20b', region='rg_jp', wtheme='wt_sp_ski', expr='e_excited', pose='p_jump', bg='b_ski', weather='we_clear', shot='c_full', angle='v_eye', lens='z_24', motion='mo_freeze', tone='o_vivid', mood=['m_energy'])),
  # ---- 季節・お祝い ----
  dict(id='pf_hatsumode', c='season', name='初詣（振袖の女性）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', scene='sc_hatsu', event='ev_newyear', season='se_win', num='n1', age='g20a', region='rg_jp', harr='ha_wa', hacc=['hk_kan'], makeup=['mk_wa'], wtheme='wt_furisode', expr='e_soft', gaze='gz_down', hand=['hd_pray'], pose='p_stand', bg='b_shrine', time='t_morn', light='l_soft', shot='c_knee', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_jp', mood=['m_festive', 'm_elegant'])),
  dict(id='pm_hatsumode', c='season', name='初詣（着物の男性）', s=dict(kind='km', purpose='pu_post', ar='a45', style='s_photo', scene='sc_hatsu', event='ev_newyear', season='se_win', num='n1', age='g30', region='rg_jp', hlen='hl_s', hcol='hc_bk', wtheme='wt_kimono', outer='ot_haori', expr='e_calm', gaze='gz_cam', pose='p_stand', bg='b_shrine', time='t_morn', light='l_soft', shot='c_knee', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_jp', mood=['m_festive'])),
  dict(id='pf_gradu', c='season', name='大学の卒業式（袴の女性）', s=dict(kind='kf', purpose='pu_memory', ar='a23', style='s_photo', scene='sc_gradu', season='se_spr', num='n1', age='g20a', region='rg_jp', hlen='hl_l', harr='ha_half', hacc=['hk_ribbon'], wtheme='wt_hakama', item=['i_flower'], expr='e_smile', gaze='gz_cam', pose='p_stand', bg='b_sakura', time='t_after', light='l_soft', shot='c_full', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_pastel', mood=['m_fresh', 'm_festive'])),
  dict(id='pm_gradu', c='season', name='大学の卒業式（スーツの男性）', s=dict(kind='km', purpose='pu_memory', ar='a23', style='s_photo', scene='sc_gradu', season='se_spr', num='n1', age='g20a', region='rg_jp', hlen='hl_s', hcol='hc_bk', wtheme='wt_suit', acc=['ac_tie'], item=['i_certificate'], expr='e_smile', gaze='gz_cam', pose='p_stand', bg='b_sakura', time='t_after', light='l_soft', shot='c_full', angle='v_eye', lens='z_85', dof='d_bokeh', tone='o_pastel', mood=['m_fresh', 'm_festive'])),
  dict(id='pp_kanreki', c='season', name='還暦のお祝い（家族の記念写真）', s=dict(kind='kp', purpose='pu_memory', ar='a32', style='s_photo', shoot='sp_photostudio', scene='sc_kanreki', num='n3', rel='rl_fam', age='g60', region='rg_jp', expr='e_smile', gaze='gz_cam', pose='p_stand', bg='b_grad', light='l_studio', shot='c_full', angle='v_eye', lens='z_50', dof='d_f8', tone='o_warm', mood=['m_warm', 'm_festive'], real=['re_skin', 're_asym'], avoid=['v_extra'])),
  dict(id='pl_mothers', c='season', name='母の日のカード（カーネーション）', s=dict(kind='kpl', purpose='pu_thanks', ar='a45', style='s_water', plant='pl_carn', pstate='ps_bouq', event='ev_thanks', light='l_soft', tone='o_pastel', mood=['m_warm'], font='ft_hand'), f={'text': 'いつもありがとう'}),
  dict(id='pl_tanabata', c='season', name='七夕の笹かざり（天の川）', s=dict(kind='kpl', purpose='pu_post', ar='a45', style='s_water', plant='pl_bamboo', event='ev_tanabata', sky='sk_milky', time='t_night', tone='o_cool', mood=['m_dreamy'])),
  dict(id='pd_tsukimi', c='season', name='お月見（月見団子とすすき）', s=dict(kind='kfood', purpose='pu_post', ar='a45', style='s_photo', shoot='sp_food', fdish='fd_tsukimi', fplate='fp_simple', fware='fw_wood', fprops=['fo_washi'], event='ev_tsukimi', time='t_night', light='l_moon', tone='o_jp', mood=['m_quiet'])),
  dict(id='pf_momiji', c='season', name='紅葉狩り（ニットの女性）', s=dict(kind='kf', purpose='pu_post', ar='a45', style='s_photo', scene='sc_autumn', season='se_aut', num='n1', age='g30', region='rg_jp', hlen='hl_m', hcol='hc_dbr', top=['tp_knit'], outer='ot_longcard', wcol=['wc_br', 'wc_cr'], expr='e_soft', gaze='gz_up', pose='p_lookup', bg='b_momiji', time='t_after', light='l_komore', shot='c_waist', angle='v_eye', lens='z_85', dof='d_f14', tone='o_warm', mood=['m_calm'])),
  dict(id='pp_xmasparty', c='season', name='クリスマスのホームパーティー（友だち）', s=dict(kind='kp', purpose='pu_post', ar='a45', style='s_photo', scene='sc_xmas', event='ev_xmas', num='n3', rel='rl_friend', age='g20b', region='rg_jp', item=['i_wine'], expr='e_laugh', gaze='gz_other', pose='p_toast', bg='b_home', light='l_fairy', shot='c_waist', angle='v_eye', lens='z_35', dof='d_bokeh', ptech=['pt_bokeh'], tone='o_warm', mood=['m_festive', 'm_cozy'])),
  # ---- 創作・趣味 ----
  dict(id='pf_anglesheet', c='create', name='アングルの見比べ（アニメの女性）', s=dict(kind='kf', purpose='pu_chara', ar='a169', style='s_anime', num='n1', age='g20a', hlen='hl_bob', bang='bg_full', hcol='hc_dbr', top=['tp_blouse'], bottom='bt_long', wcol=['wc_wh', 'wc_nv'], expr='e_smile', bg='b_plain', light='l_soft', sheet='sh_angle', tone='o_nat')),
  dict(id='pm_shotsheet', c='create', name='写る範囲の見比べ（アニメの男性）', s=dict(kind='km', purpose='pu_chara', ar='a169', style='s_anime', num='n1', age='g20a', hlen='hl_s', hstyle=['hs_mash'], hcol='hc_bk', top=['tp_hood'], bottom='bt_jeans', wcol=['wc_gy'], expr='e_calm', bg='b_plain', light='l_soft', sheet='sh_shot', tone='o_nat')),
  dict(id='pd_techzukan', c='create', name='技法の見比べ図鑑（カメラの角度）', s=dict(kind='kdiag', purpose='pu_teach', ar='a11', style='s_anime', dtype='dt_tech', dcol='dc_full', dline='dl_thin', dtext='dx_label', tone='o_nat'), f={'what': 'カメラの角度（目の高さ・やや上から・真上から・下から・横から・後ろから）を、同じ女性のキャラクターで見比べる'}),
  dict(id='pm_mangaimpact', c='create', name='漫画の見せ場（集中線とインパクト）', s=dict(kind='km', purpose='pu_illust', ar='a23', style='s_manga', num='n1', age='g20a', hlen='hl_s', hstyle=['hs_spike'], expr='e_determined', gaze='gz_cam', pose='p_kamae', shot='c_waist', angle='v_dutch', mfx=['mf_focus', 'mf_impact', 'mf_speed'], tone='o_mono', mood=['m_tense'])),
  dict(id='pf_shoujo', c='create', name='少女漫画の表紙風', s=dict(kind='kf', purpose='pu_cover', ar='a23', style='s_anime', num='n1', age='g20a', hlen='hl_l', hstyle=['hs_wave'], hcol='hc_br', expr='e_dreamy', gaze='gz_cam', pose='p_lookback', mfx=['mf_flower', 'mf_sparkle'], pos='ps_c', tone='o_pastel', mood=['m_romance', 'm_dreamy'])),
  dict(id='pf_tachie', c='create', name='配信の立ち絵（オリジナルのキャラクター）', s=dict(kind='kf', purpose='pu_stream', ar='a916', style='s_tachie', num='n1', age='g20a', hlen='hl_l', hcol='hc_sv', wtheme='wt_sf', expr='e_smile', gaze='gz_cam', pose='p_stand', bg='b_plain', shot='c_full', tone='o_vivid', avoid=['v_text'])),
  dict(id='pa_diorama', c='create', name='ジオラマ風の商店街（ミニチュア）', s=dict(kind='karch', purpose='pu_post', ar='a32', style='s_dio', btype='bt_arcade', aview='av_busy', time='t_after', lens='z_tilt', angle='v_highs', tone='o_vivid', mood=['m_fun'])),
  dict(id='pa_cyber', c='create', name='雨の夜のサイバーパンクの街', s=dict(kind='karch', purpose='pu_pcwall', ar='a169', style='s_cyber', btype='bt_night', weather='we_rain', time='t_night', light='l_neon', ptech=['pt_puddle'], tone='o_neon', mood=['m_future'])),
  dict(id='pa_ukiyo', c='create', name='浮世絵風の雪の町並み', s=dict(kind='karch', purpose='pu_room', ar='a23', style='s_ukiyo', btype='bt_town', season='se_win', weather='we_snow', tone='o_jp', mood=['m_quiet'])),
  # ---- 動物・物・場所 ----
  dict(id='po_jewel', c='thing', name='アクセサリーの商品写真（白背景）', s=dict(kind='kobj', purpose='pu_product', ar='a11', style='s_photo', shoot='sp_prod', otype='ob_jewel', oplace='op_stand', obg='og_white', oshadow='os_soft', odetail=['od_tex'], light='l_studio', lens='z_macro', dof='d_f8', tone='o_nat', mood=['m_lux', 'm_clean'], avoid=['v_text'])),
  dict(id='po_plantroom', c='thing', name='観葉植物のある部屋（モンステラ）', s=dict(kind='kpl', purpose='pu_blog', ar='a45', style='s_photo', plant='pl_mon', pstate='ps_pot', bg='b_home', time='t_morn', light='l_win', tone='o_nat', mood=['m_calm'])),
  dict(id='pa_catowner', c='thing', name='猫と飼い主の手', s=dict(kind='ka', purpose='pu_petmemo', ar='a45', style='s_photo', anum='an1', ani='an_cat', catb='cb_kiji', aage='aa_adult', apose='ap_lie', aexpr='ae_sweet', awith=['aw_owner'], bg='b_home', light='l_win', shot='c_close', dof='d_f14', tone='o_warm', mood=['m_cozy'])),
  dict(id='pa_enaga', c='thing', name='雪の枝にとまるシマエナガ', s=dict(kind='ka', purpose='pu_wall', ar='a916', style='s_photo', anum='an1', ani='an_enaga', afur='af_fluffy', apose='ap_sit', season='se_win', weather='we_snow', bg='b_forest', lens='z_200', dof='d_f14', tone='o_high', mood=['m_cute'])),
  dict(id='pa_nightcity', c='thing', name='高層ビルの夜景（高い所から）', s=dict(kind='karch', purpose='pu_pcwall', ar='a169', style='s_photo', btype='bt_tower', time='t_blue', angle='v_highs', lens='z_24', tone='o_cool', mood=['m_epic'])),
  dict(id='pa_kominka', c='thing', name='古民家の縁側（夏の午後）', s=dict(kind='karch', purpose='pu_tour', ar='a32', style='s_photo', btype='bt_kominka', season='se_sum', time='t_after', light='l_komore', aview='av_empty', tone='o_nat', mood=['m_quiet'])),
  dict(id='pd_teishoku', c='thing', name='定食の写真（メニュー用）', s=dict(kind='kfood', purpose='pu_menu', ar='a43', style='s_photo', shoot='sp_food', fdish='fd_teishoku', fplate='fp_ichiju', fware='fw_wa', fstate=['fs_steam'], fprops=['fo_table', 'fo_chop'], angle='v_high', light='l_win', lens='z_50', dof='d_f8', tone='o_warm', mood=['m_warm'])),
]
VID_PRESETS += [
  dict(id='vf_puri', c='life', name='プリクラ風の動画（友だち2人・縦）', s=dict(kind='kf', vpurpose='vu_sns', vstyle='vs_sns', num='n2', age='g20a', region='rg_jp', wtheme='wt_korean', mvp=['mp_laugh', 'mp_heart'], bg='b_photobooth', light='l_booth', vshot='vh_bust', vdir='vd_front', vangle='va_high', vmove='vm_static', vfx=['vf_sparkle', 'vf_freeze'], tone='o_pastel', mood=['m_cute', 'm_fun'], vaudio=['vo_sfx', 'vo_music'], vmusic='vu_pop', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_hand'])),
  dict(id='vf_shoot', c='life', name='撮影会のワンシーン（公園・夕方）', s=dict(kind='kf', vstyle='vs_cine', age='g20b', region='rg_jp', hlen='hl_l', hcol='hc_br', mvp=['mp_turn', 'mp_laugh'], bg='b_park', time='t_gold', light='l_back', vshot='vh_med', vdir='vd_34', vangle='va_eye', vmove='vm_arc', vcamspd='vc_slow', vlens='vl_bokeh', vpace='vp_slowmo', mood=['m_dreamy'], vaudio=['vo_music'], vmusic='vu_piano', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
  dict(id='vf_hatsumode', c='season', name='初詣で手を合わせる（振袖）', s=dict(kind='kf', vpurpose='vu_greet', vstyle='vs_real', age='g20a', region='rg_jp', wtheme='wt_furisode', mvp=['mp_bow'], bg='b_shrine', event='ev_newyear', season='se_win', time='t_morn', light='l_soft', vshot='vh_full', vdir='vd_34', vmove='vm_dolly', vcamspd='vc_slow', mood=['m_festive'], vaudio=['vo_amb', 'vo_music'], vamb=['va_bellt', 'va_bird'], vmusic='vu_wa', vratio='vr_169', vlen='vd_8', vreal=['vr_same', 'vr_phys'])),
  dict(id='vf_gradu', c='season', name='卒業式の袴で振り返る', s=dict(kind='kf', vpurpose='vu_memory', vstyle='vs_real', age='g20a', region='rg_jp', wtheme='wt_hakama', mvp=['mp_turn', 'mp_wave'], bg='b_sakura', season='se_spr', weather='we_petal', light='l_soft', vshot='vh_full', vdir='vd_34b', vmove='vm_static', vpace='vp_slowmo', mood=['m_fresh'], vaudio=['vo_music'], vmusic='vu_piano', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
  dict(id='vc_impact', c='create', name='アニメの見せ場（インパクトフレーム）', s=dict(kind='km', vpurpose='vu_story', vstyle='vs_anime', age='g20a', mvp=['mp_kime'], vshot='vh_cu', vangle='va_dutch', vmove='vm_crash', vcamspd='vc_fast', vfx=['vf_impact', 'vf_focus', 'vf_shake', 'vf_speed'], mood=['m_tense'], vaudio=['vo_sfx', 'vo_music'], vmusic='vu_trailer', vratio='vr_169', vlen='vd_4')),
  dict(id='vc_shatter', c='create', name='ガラスが割れて場面が変わる（アニメ）', s=dict(kind='kf', vpurpose='vu_story', vstyle='vs_anime', age='g20a', mvp=['mp_turn'], vshot='vh_med', vmove='vm_dolly', vcut='ct_two', vtrans='tr_shatter', vfx=['vf_cutin', 'vf_sparkle'], mood=['m_myst'], vaudio=['vo_sfx', 'vo_music'], vmusic='vu_orch', vratio='vr_169', vlen='vd_8')),
  dict(id='vo_slider', c='work', name='商品をスライダーで見せる（腕時計）', s=dict(kind='kobj', vpurpose='vu_product', vstyle='vs_cm', otype='ob_watch', mvobj=['mo_light'], vshot='vh_ecu', vmove='vm_slider', vcamspd='vc_slow', vlens='vl_macro', light='l_drama', tone='o_low', mood=['m_lux'], vaudio=['vo_music'], vmusic='vu_elec', vratio='vr_169', vlen='vd_6', vreal=['vr_flick', 'vr_light'], vavoid=['vx_text'])),
  dict(id='vo_reveal', c='work', name='物かげから新商品（リビール）', s=dict(kind='kobj', vpurpose='vu_ad', vstyle='vs_cm', otype='ob_earbuds', mvobj=['mo_float'], vmove='vm_reveal', vlens='vl_bokeh', light='l_back', tone='o_cool', mood=['m_future'], vaudio=['vo_sfx', 'vo_music'], vmusic='vu_elec', vratio='vr_916', vlen='vd_6', vreal=['vr_flick'], vavoid=['vx_text'])),
  dict(id='vd_topspin', c='thing', name='定食を真上から回って見せる', s=dict(kind='kfood', vpurpose='vu_sns', vstyle='vs_cook', fdish='fd_teishoku', mvfood=['mf_steam'], vangle='va_top', vmove='vm_topspin', vcamspd='vc_slow', light='l_win', tone='o_warm', mood=['m_warm'], vaudio=['vo_amb', 'vo_music'], vamb=['va_cup'], vmusic='vu_lofi', vratio='vr_916', vlen='vd_8')),
  dict(id='vm_gimbalwalk', c='life', name='夜の街を歩く男性（後ろから・ジンバル）', s=dict(kind='km', vstyle='vs_cine', age='g30', region='rg_jp', wtheme='wt_cityboy', mvp=['mp_walk', 'mp_turn'], bg='b_city', time='t_blue', light='l_neon', vshot='vh_full', vdir='vd_back', vmove='vm_gimbal', vlens='vl_ana', tone='o_teal', mood=['m_cool'], vaudio=['vo_amb', 'vo_music'], vamb=['va_city', 'va_step'], vmusic='vu_lofi', vratio='vr_169', vlen='vd_8', vreal=['vr_same', 'vr_cam'])),
  dict(id='va_castle', c='thing', name='お城へクレーンで降りていく', s=dict(kind='karch', vstyle='vs_cine', btype='bt_castle', mvarch=['mar_people'], season='se_spr', vangle='va_birds', vmove='vm_cranedown', vcamspd='vc_slow', light='l_soft', tone='o_nat', mood=['m_epic'], vaudio=['vo_music'], vmusic='vu_wa', vratio='vr_169', vlen='vd_10', vreal=['vr_flick'])),
  dict(id='vp_team', c='work', name='チームの集合（会社の紹介）', s=dict(kind='kp', vpurpose='vu_intro', vstyle='vs_real', num='n5', wtheme='wt_bc', mvp=['mp_laugh', 'mp_clap'], bg='b_office', light='l_win', vshot='vh_wide', vmove='vm_out', vcamspd='vc_slow', mood=['m_bright', 'm_pro'], vaudio=['vo_music'], vmusic='vu_pop', vratio='vr_169', vlen='vd_8', vreal=['vr_same', 'vr_phys'], vavoid=['vx_extra'])),
  dict(id='vf_gymramp', c='life', name='ジムのトレーニング（スピードランプ）', s=dict(kind='kf', vpurpose='vu_sports', vstyle='vs_sns', age='g30', region='rg_jp', wtheme='wt_sport', mvp=['mp_jump'], bg='b_gym', vshot='vh_full', vmove='vm_hand', vfx=['vf_ramp'], vpace='vp_fast', mood=['m_energy'], vaudio=['vo_music'], vmusic='vu_edm', vratio='vr_916', vlen='vd_6', vreal=['vr_same', 'vr_phys'])),
  dict(id='vp_xmastoast', c='season', name='友だちとクリスマスの乾杯', s=dict(kind='kp', vpurpose='vu_celebrate', vstyle='vs_real', num='n3', age='g20b', region='rg_jp', mvp=['mp_toast', 'mp_laugh'], bg='b_home', event='ev_xmas', light='l_fairy', vshot='vh_med', vmove='vm_dolly', vlens='vl_bokeh', mood=['m_festive'], vaudio=['vo_amb', 'vo_music'], vamb=['va_cup'], vmusic='vu_xmas', vratio='vr_169', vlen='vd_6', vreal=['vr_same', 'vr_hand'])),
]

# =====================================================================
# 選択肢の追加の記録（build/trends.json）：毎週の「人気の要素」の追加もここから入る
# 項目の形は tools/trend_rules.md。新しい選択肢は ja があるもの（定義もここで足す）
# =====================================================================
import json as _json, os as _os
_TRF = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'trends.json'), encoding='utf-8'))
IMG_TRENDS = []
for _e in reversed(_TRF['items']):
    if 'preset' in _e:
        assert any(p['id'] == _e['preset'] for p in (VID_PRESETS if _e.get('v') else IMG_PRESETS)), ('trend preset', _e['preset'])
    elif _e.get('v'):
        assert _e['k'] in _V and 'ja' not in _e, ('trend video', _e)
        assert _e.get('group') or any(o[0] == _e['id'] for o in _V[_e['k']]['opts']), ('trend video id', _e)
    elif _e.get('group'):
        assert _e['k'] in _G, ('trend group', _e)
    else:
        assert _e['k'] in _G, ('trend group', _e)
        if 'ja' in _e:
            _ext(_e['k'], [[_e['id'], _e['label'], _e['ja'], _e['en'], _e['tag']]])
            if _e.get('after'): _place(_e['k'], _e['id'], _e['after'])
            if _e.get('only') == 'f': _fo(_e['k'], [_e['id']])
            if _e.get('only') == 'm': _mo(_e['k'], [_e['id']])
            if _e.get('alias'): IMG_ALIAS[_e['id']] = _e['alias']
        assert any(o[0] == _e['id'] for o in _G[_e['k']]['opts']), ('trend id', _e)
    IMG_TRENDS.insert(0, {x: _e[x] for x in ('k', 'id', 'preset', 'group', 'grow', 'v', 'at', 'by', 'why', 'src') if x in _e})
IMG_TRENDS_UPDATED = _TRF.get('updated', '')
