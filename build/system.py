# 第3段：体系（公的な枠組み・資格の範囲）と、レベル×領域の到達目標（確認日 2026-12-30）
LEVELS = [(1, '入門', '知って、安全に使える'), (2, '実務', '仕事で使いこなせる'), (3, '設計', '仕組みを作り、任せ方を決められる')]
DOMAINS = [
 ('know', 'しくみを知る', 'AI・機械学習・深層学習・生成 AI が、どう動き、何が得意で何が苦手かをわかる'),
 ('data', 'データで考える', 'データを読み、指標で測り、相関と因果を分けて判断する'),
 ('use', '頼んで使いこなす', '目的に合った頼み方・道具・形で、質の高い結果を引き出す'),
 ('check', '確かめて評価する', '出力を確かめ、基準と質問集で測り、改善を続ける'),
 ('safe', '安全・法律・倫理', '情報・権利・公平・ルールを守り、組織として管理する'),
 ('build', '仕事に組み込む', '任せる範囲を決め、仕事を分け、つなぎ、自動にする'),
 ('grow', '変化に向き合う', '動向を追い、試し、学び続け、人の役割を考える'),
]
# ---------- 公的な枠組み ----------
FW_DSS = [  # デジタルスキル標準 DX リテラシー標準（ver.2.0）の構成
 ('mind', 'マインド・スタンス', ['変化への適応', '事実に基づく判断', '常識にとらわれない発想', '反復的なアプローチ', 'コラボレーション', '柔軟な意思決定', '顧客・ユーザーへの共感']),
 ('why', 'Why（DX の背景）', ['社会の変化', '顧客価値の変化', '競争環境の変化']),
 ('what', 'What（データ・技術）', ['社会におけるデータ', 'データを読む・説明する', 'データを扱う', 'データによって判断する', 'AI', 'クラウド', 'ハードウェア・ソフトウェア', 'ネットワーク']),
 ('how', 'How（データ・技術の利活用）', ['データ・デジタル技術の活用事例', 'ツール利用', 'セキュリティ', 'モラル', 'コンプライアンス']),
]
FW_AIL = [  # OECD・欧州委員会 AI リテラシーの枠組み（2026-06-18 最終版）。名前は作成者の訳（要旨）
 ('E', 'AI とかかわる（Engage）', [
   ('E1', 'いろいろな場面での AI の役割と影響に気づく'),
   ('E2', 'AI がどう仕事をするかを、思いこみを正すことばで説明する'),
   ('E3', 'AI の出力を、受け入れるか・直すか・捨てるかを評価する'),
   ('E4', '予測の AI のおすすめが、見方を広げも狭めもすることを調べる'),
   ('E5', 'AI がエネルギーや資源をどう使うかを比べる'),
   ('E6', 'AI が社会の偏りを強めうることを説明する'),
   ('E7', 'AI の使い方が、倫理の原則や人の価値に合っているかを分析する')]),
 ('C', 'AI で作る（Create）', [
   ('C1', '自分の考えをもとに、AI で新しい見方をさぐる'),
   ('C2', 'いろいろな AI で、考えを形にし、試作し、組み合わせる'),
   ('C3', '生成 AI に指示して意見をもらい、結果を直し、ふり返りに使う'),
   ('C4', 'AI が、作品の本物らしさと知的財産を守りも傷つけもすることを分析する')]),
 ('M', 'AI を管理する（Manage）', [
   ('M1', '作業の性質から、AI を使うかを決める'),
   ('M2', 'しくみを比べて、合う AI の方法を選ぶ'),
   ('M3', '問題を分けて、AI に自動で任せるか手伝わせるかを決める'),
   ('M4', '問題を解くあいだ、AI の使い方を見張り、評価する')]),
 ('S', 'AI を形づくる（Shape）', [
   ('S1', 'AI システムがどう働くはずか、だれ向けか、限界は何かを調べる'),
   ('S2', '基準・期待する結果・テストケース・利用者の声で AI システムを評価する'),
   ('S3', 'データの出どころ・選び方・流れがふるまいにどう効くかに気を配って設計する'),
   ('S4', '人の幸せと社会のために AI システムを改善する')]),
]
FW_UN_DIM = [('hm', '人間中心のマインド'), ('eth', 'AI の倫理'), ('tech', 'AI の技術と応用'), ('sys', 'AI システムの設計')]
FW_UN_LV = [('u', '理解する'), ('a', '使う'), ('c', '作る')]
# G検定の大項目（JDLA・G2024#6 から）と、当たるカード
GK = [
 (1, '人工知能とは', ['ai', 'history', 'symbolic', 'genai']),
 (2, '人工知能をめぐる動向', ['history', 'symbolic', 'ml', 'mltypes', 'rl', 'follow']),
 (3, '機械学習の概要', ['mltypes', 'regclass', 'cluster', 'rl', 'split', 'overfit', 'metrics']),
 (4, 'ディープラーニングの概要', ['ml', 'nn', 'gd', 'param']),
 (5, 'ディープラーニングの要素技術', ['nn', 'cnn', 'rnn', 'transformer', 'emb', 'transfer']),
 (6, 'ディープラーニングの応用例', ['vision', 'nlp', 'llm', 'gan', 'diffusion', 'multimodal', 'compress', 'distill', 'xai', 'rl']),
 (7, 'AIの社会実装に向けて', ['aiproj', 'mlops', 'eval', 'ax', 'physical', 'agent']),
 (8, 'AIに必要な数理・統計知識', ['stats', 'metrics', 'gd']),
 (9, 'AIに関する法律と契約', ['privacy', 'copyright', 'ip', 'contract', 'antitrust', 'law', 'euact']),
 (10, 'AI倫理・AIガバナンス', ['ethics', 'gov', 'bias', 'xai', 'deepfake', 'leak', 'airule', 'energy']),
]
# 生成AIパスポートの章と項目（2027年2月の試験からのシラバス）と、当たるカード
GP = [
 ('1', 'AIの基礎と歴史', [('AIの基本的な仕組み', ['ai', 'ml', 'mltypes']), ('機械学習', ['mltypes', 'regclass', 'split', 'overfit']), ('ニューラルネットワーク', ['nn', 'gd']), ('AIの歴史', ['history', 'symbolic'])]),
 ('2', '生成AI', [('Transformer以降の技術革新', ['transformer', 'nlp']), ('学習プロセス', ['pretrain', 'transfer', 'rl']), ('生成（推論）プロセス', ['infer', 'token', 'temp', 'context']), ('LLMの基礎', ['llm', 'param', 'halluc']), ('ChatGPTと主要モデルの動向', ['modelpick', 'openmodel', 'reason']), ('各モダリティ', ['multimodal', 'diffusion', 'video', 'voice'])]),
 ('3', 'AIエージェント', [('AIエージェントとは', ['agent', 'agentpat']), ('RAG', ['rag', 'emb']), ('仕組み', ['tooluse', 'memory', 'a2a']), ('MCP・Agent Skillsと外部連携', ['mcp', 'skill']), ('ツールと活用事例', ['coding', 'cua', 'deepres', 'nblm']), ('リスク・安全性・評価', ['agenteval', 'guard', 'excess', 'inject'])]),
 ('4', 'リスク予防・AI倫理・ガバナンス', [('基本マインドセット', ['factcheck', 'halluc']), ('代表的リスク', ['owasp10', 'aisec', 'deepfake']), ('シャドーAIと企業コンプライアンス', ['shadow', 'airule']), ('AI出力の評価と検証', ['factcheck', 'eval', 'ground']), ('個人情報・プライバシー・秘密保持', ['privacy', 'leak', 'ip']), ('著作権・知的財産・生成物の権利', ['copyright', 'ip', 'c2pa', 'synthid']), ('AI倫理とAI事業者ガイドライン', ['ethics', 'bias']), ('AIガバナンスと社内ガイドライン', ['gov', 'airule']), ('AI法・国際ルール・AI安全保障', ['law', 'euact', 'sovereign'])]),
 ('5', '実践と活用事例', [('プロンプトエンジニアリング', ['prompt', 'fewshot', 'cot', 'chain', 'struct', 'metap', 'sysprompt']), ('文書作成・コミュニケーション', ['longdoc', 'gem']), ('企画・マーケティング', ['ax', 'deepres']), ('クリエイティブ制作', ['imgprompt', 'video']), ('データ分析・リサーチ', ['dataan', 'deepres', 'stats']), ('開発・業務自動化', ['coding', 'chain', 'agent']), ('業種別', ['physical', 'vision'])]),
]
FW_SRC = ['jp_dss2', 'meti_dss23', 'oecd_ail', 'unesco_cf', 'mdash_lit', 'c_g', 'c_guga_sy', 'eu_art4']
# ---------- レベル×領域の到達目標（「できる」の形）と対応 ----------
GOALS = {
 ('know', 1): dict(can=['AI・機械学習・深層学習・生成 AI・LLM の関係を、たとえを使って人に説明できる', 'LLM が次のトークンを予測して文を作ることと、そこからまちがいが起きることを説明できる', '機械学習の3つの学び方（教師あり・教師なし・強化学習）を、身近な例で見分けられる'],
   cards=['ai', 'history', 'symbolic', 'ml', 'mltypes', 'genai', 'llm', 'token', 'param', 'context', 'halluc'], dss=['what:AI'], ail=['E1', 'E2'], un=['tech:u'], gk=[1, 2, 3], gp=['1', '2']),
 ('know', 2): dict(can=['深層学習の学び方（重み・損失・勾配降下・誤差逆伝播）と、過学習の意味を説明できる', 'CNN・RNN・Transformer・拡散モデル・GAN が何を得意とするかを比べられる', '事前学習・微調整・転移学習・RAG のちがいを、仕事の例で説明できる'],
   cards=['nn', 'gd', 'overfit', 'cnn', 'rnn', 'transformer', 'vision', 'nlp', 'diffusion', 'gan', 'pretrain', 'transfer', 'rl', 'infer', 'rag'], dss=['what:AI'], ail=['E2', 'M2'], un=['tech:a'], gk=[4, 5, 6], gp=['2']),
 ('know', 3): dict(can=['仕事の条件（精度・速さ・費用・データの置き場所）から、モデルと動かす場所を選び、理由を説明できる', '直したい問題に、プロンプト・RAG・微調整・蒸留・量子化のどれで対応するかを決められる'],
   cards=['modelpick', 'costopt', 'ondevice', 'openmodel', 'distill', 'compress', 'sovereign'], dss=['what:AI', 'what:クラウド'], ail=['M2', 'S1'], un=['tech:c', 'sys:a'], gk=[6, 7], gp=['2']),
 ('data', 1): dict(can=['平均値・中央値・最頻値を使い分け、ばらつきも見てデータを読める', '相関があっても原因とは限らないことを、例で説明できる'],
   cards=['stats', 'regclass', 'dataan'], dss=['what:データを読む・説明する', 'what:データによって判断する'], ail=[], un=['tech:u'], gk=[8], gp=['5']),
 ('data', 2): dict(can=['分類の結果から混同行列を作り、正解率・適合率・再現率を計算して、どれを重く見るかを決められる', '訓練・検証・テストの分け方と過学習のしるしから、評価の結果が信頼できるかを判断できる', '相関と因果を分け、交絡の候補を挙げて分析の結論を点検できる'],
   cards=['metrics', 'split', 'overfit', 'cluster', 'xai'], dss=['what:データによって判断する', 'what:データを扱う'], ail=['S2'], un=['tech:a'], gk=[3, 8], gp=['5']),
 ('data', 3): dict(can=['本番で精度が落ちるしくみ（データの変化）をふまえ、見張る指標と学び直しの条件を設計できる', '評価の指標を、仕事の損得（見逃しと誤検知のどちらが高くつくか）から決められる'],
   cards=['mlops', 'aiproj', 'metrics'], dss=['what:データによって判断する', 'mind:反復的なアプローチ'], ail=['S2', 'S3'], un=['sys:c'], gk=[7], gp=['3']),
 ('use', 1): dict(can=['役割・作業・背景・形（と例）を入れて、ねらいどおりの結果を出す頼み方ができる', '長い資料の渡し方と、いつもの指示（Gem・プロジェクト）を使い分けられる', '場面・光・カメラを決めて画像を作り、1か所ずつ直せる'],
   cards=['prompt', 'fewshot', 'sysprompt', 'longdoc', 'gem', 'imgprompt', 'multimodal'], dss=['how:ツール利用'], ail=['C1', 'C2', 'C3'], un=['tech:a'], gk=[6], gp=['5']),
 ('use', 2): dict(can=['大きな仕事を段に分け（連鎖）、考えさせてから答えさせ、決まった形（表・JSON）で出させられる', '調べもの（Deep Research）・資料の学習（Notebook）・データ分析（コードの実行）を目的で使い分けられる'],
   cards=['chain', 'cot', 'reason', 'struct', 'deepres', 'nblm', 'dataan'], dss=['how:ツール利用', 'how:データ・デジタル技術の活用事例'], ail=['C3', 'M2'], un=['tech:a'], gk=[6], gp=['5']),
 ('use', 3): dict(can=['チームで使える頼み方（テンプレート・Gem・スキル）を作り、評価して改善し続けられる', '画像・動画・文章を組み合わせた教材を、権利と表示に気を配って作れる'],
   cards=['skill', 'metap', 'video', 'imgprompt', 'c2pa'], dss=['how:ツール利用', 'mind:コラボレーション'], ail=['C2', 'C4'], un=['tech:c'], gk=[6], gp=['5']),
 ('check', 1): dict(can=['AI の答えから確かめるべき点（数字・日付・固有名詞・法令）を選び、一次情報で確かめられる', 'まちがいの起き方を知り、資料を渡す・根拠を示させるなどで減らせる'],
   cards=['factcheck', 'halluc', 'ground', 'temp'], dss=['mind:事実に基づく判断'], ail=['E3'], un=['hm:u'], gk=[], gp=['4']),
 ('check', 2): dict(can=['答えのわかる質問と採点の基準で、プロンプトや AI の道具を測り、比べられる', '資料にもとづく答えの引用が本当にあるかを確かめ、答えられない質問の扱いを決められる'],
   cards=['eval', 'ground', 'rag', 'deepres'], dss=['mind:事実に基づく判断'], ail=['E3', 'S2'], un=['hm:a'], gk=[7], gp=['4']),
 ('check', 3): dict(can=['評価の質問集を作り、AI の採点を人の採点で較正して、更新のたびに回せる（回帰の評価）', 'エージェントを、最後の状態・くり返しの成功（pass^k）・記録で評価できる'],
   cards=['agenteval', 'eval', 'mlops', 'guard'], dss=['mind:事実に基づく判断', 'mind:反復的なアプローチ'], ail=['M4', 'S2'], un=['sys:c'], gk=[7], gp=['3', '4']),
 ('safe', 1): dict(can=['入れてよい情報と入れてはいけない情報を見分け、会社が認めた AI を使える（シャドー AI をしない）', '著作権・個人情報・ディープフェイクの基本の注意を知り、公開の前に点検できる'],
   cards=['leak', 'privacy', 'shadow', 'copyright', 'deepfake', 'synthid', 'airule'], dss=['how:セキュリティ', 'how:モラル', 'how:コンプライアンス'], ail=['C4', 'E7'], un=['eth:u'], gk=[9, 10], gp=['4']),
 ('safe', 2): dict(can=['AI のサービスの規約と契約を、データの学習への利用・保存・規約の変更の観点で点検できる', '使い方の案に、AI 事業者ガイドラインの10の指針を当ててリスクを洗い出せる', 'プロンプトインジェクションと過剰な権限の危険を知り、道具をつなぐ権限を最小にできる'],
   cards=['contract', 'ip', 'ethics', 'bias', 'law', 'euact', 'inject', 'excess'], dss=['how:コンプライアンス', 'how:セキュリティ'], ail=['E6', 'E7'], un=['eth:a'], gk=[9, 10], gp=['4']),
 ('safe', 3): dict(can=['組織の AI のルールと体制（ガバナンス）を、公的な指針と規格を下じきに設計できる', '人に影響する使い方（採用・評価）に、公平性・説明・人の判断の仕組みを組み込める', 'AI をねらう攻撃と LLM アプリのリスクをふまえ、開発・導入の契約と点検を進められる'],
   cards=['gov', 'airule', 'antitrust', 'xai', 'owasp10', 'aisec', 'contract'], dss=['how:コンプライアンス', 'how:セキュリティ'], ail=['E7', 'S4'], un=['eth:c'], gk=[9, 10], gp=['4']),
 ('build', 1): dict(can=['自分の仕事を棚卸しし、任せる・下書きだけ・任せない、を理由つきで仕分けられる', 'くり返す仕事を、いつもの指示を持った自分専用の AI（Gem・プロジェクト）にできる'],
   cards=['agent', 'ax', 'gem', 'skill', 'memory'], dss=['mind:常識にとらわれない発想', 'how:データ・デジタル技術の活用事例'], ail=['M1'], un=['sys:u'], gk=[7], gp=['3', '5']),
 ('build', 2): dict(can=['業務の流れを書き、AI を入れる場所と人が確かめる場所を決められる', '資料を入れた AI（RAG）や道具を使う AI（MCP）を、小さく作って試せる', 'エージェントの型（連鎖・振り分け・並列・指揮・評価と改善）から、仕事に合う型を選べる'],
   cards=['aiproj', 'agentpat', 'rag', 'tooluse', 'mcp', 'emb'], dss=['mind:反復的なアプローチ', 'how:ツール利用'], ail=['M3'], un=['sys:a'], gk=[7], gp=['3']),
 ('build', 3): dict(can=['任せる範囲・道具と権限・承認・記録・評価を決めて、安全なエージェントを設計できる', '手作業→型→道具→つなぐ→自動→任せる、の順で仕組みを育て、段ごとに測って進められる'],
   cards=['guard', 'a2a', 'cua', 'coding', 'agenteval', 'chain'], dss=['mind:反復的なアプローチ', 'mind:柔軟な意思決定'], ail=['M3', 'S3', 'S4'], un=['sys:c'], gk=[7], gp=['3']),
 ('grow', 1): dict(can=['公式の発表を日付つきで追い、自分の仕事への影響を短く書ける', 'AI リテラシーの公的な枠組みと資格の範囲を知り、自分の学びの目標を決められる'],
   cards=['follow', 'literacy', 'dss', 'cert'], dss=['mind:変化への適応', 'why:社会の変化'], ail=['E1'], un=['hm:u'], gk=[2], gp=['1']),
 ('grow', 2): dict(can=['新しい機能を自分の仕事で試し、使いどころ・注意・試し方を同僚に共有できる', 'AI と電力・世界モデル・フィジカル AI など、これからの論点を説明できる'],
   cards=['voice', 'coding', 'energy', 'world', 'physical'], dss=['mind:変化への適応', 'mind:コラボレーション'], ail=['E5', 'C3'], un=['hm:a'], gk=[2, 7], gp=['2', '5']),
 ('grow', 3): dict(can=['チームや部署の AI の活用（AX）の目標と指標を決め、学びの計画（研修・資格・評価）を作れる', '人の役割（判断・責任・関係づくり）を見直し、AI 前提の仕事のやり方を提案できる'],
   cards=['ax', 'sovereign', 'physical', 'literacy', 'dss'], dss=['mind:変化への適応', 'why:競争環境の変化', 'mind:顧客・ユーザーへの共感'], ail=['S4'], un=['hm:c'], gk=[7], gp=['5']),
}
from practice import EX, CASES2, PROJ, KATA
from course2 import COURSE2, OLD_COURSE
