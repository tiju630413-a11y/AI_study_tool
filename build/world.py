# 動向・事例・ツールの比較・安全のチェック・作り方
# ---------- 動向（日付順） ----------
# area：モデル・製品・標準・政策と法令・日本
TL = [
 dict(d='2024-03-15', a='政策と法令', t='文化庁「AIと著作権に関する考え方について」', b='学習・生成と利用・AI 生成物の著作物性の考え方を整理（7月31日にチェックリスト&ガイダンス）。', src=['jp_cr'], c=['copyright']),
 dict(d='2024-04', a='政策と法令', t='AI事業者ガイドライン 第1.0版', b='3つのガイドラインを1つにまとめ、開発者・提供者・利用者ごとの指針に。', src=['jp_glipa'], c=['law']),
 dict(d='2024-08-01', a='政策と法令', t='EU の AI 法が発効', b='リスクの大きさで義務を変える法律。日付を分けて順に適用。', src=['eu_hunton'], c=['euact']),
 dict(d='2024-11', a='標準', t='OWASP Top 10 for LLM Applications 2025', b='プロンプトインジェクションと機密情報の漏えいが上位に。', src=['tm_owasp'], c=['owasp10']),
 dict(d='2024-12-19', a='標準', t='Anthropic「Building effective agents」', b='ワークフローとエージェントを分け、5つのパターンと3原則を示す。', src=['a_agents'], c=['agentpat']),
 dict(d='2025-02-02', a='政策と法令', t='EU：禁止される使い方と AI リテラシーの義務', b='AI 法の最初の適用。', src=['eu_hunton'], c=['euact']),
 dict(d='2025-03', a='政策と法令', t='AI事業者ガイドライン 第1.1版', b='最初の改定。', src=['jp_gl12'], c=['law']),
 dict(d='2025-08-02', a='政策と法令', t='EU：汎用 AI モデル（GPAI）の義務', b='大きな基盤モデルを出す会社の義務が始まる。', src=['eu_hunton'], c=['euact']),
 dict(d='2025-12-09', a='標準', t='MCP が Linux Foundation の Agentic AI Foundation へ', b='Anthropic が寄贈。goose・AGENTS.md とともに最初のプロジェクトに。', src=['lf_aaif', 'a_mcpdon'], c=['mcp']),
 dict(d='2025-12-23', a='日本', t='初の「人工知能基本計画」を閣議決定', b='AI を使う・創る・信頼性を高める・AI と協働する、の4つの柱。', src=['jp_plan1'], c=['law']),
 dict(d='2026-01', a='製品', t='Gmail と Chrome に Gemini、Personal Intelligence', b='Google のアプリと Gemini をつなぐ。', src=['g_2026'], c=['follow']),
 dict(d='2026-02', a='モデル', t='Gemini 3.1 Pro と Nano Banana 2', b='むずかしい作業向けのモデルと、速い画像生成。', src=['g_2026'], c=['imgprompt']),
 dict(d='2026-03-31', a='日本', t='AI事業者ガイドライン 第1.2版', b='AI エージェントとフィジカル AI を追加。', src=['jp_gl', 'jp_gl12'], c=['law', 'agent']),
 dict(d='2026-04', a='日本', t='デジタルスキル標準 ver.2.0', b='AX とデータ活用の重要性から改訂。', src=['jp_dss'], c=['dss']),
 dict(d='2026-04', a='モデル', t='公開モデル Gemma 4', b='6月にはノート PC で動く 12B も。', src=['g_2026'], c=['openmodel']),
 dict(d='2026-04-23', a='モデル', t='OpenAI の GPT-5.5', b='GPT-5 系の改良版。', src=['o_gpt55'], c=['llm']),
 dict(d='2026-05-28', a='日本', t='ガバメント AI「源内」の大規模実証を開始', b='全府省庁の約18万人の政府職員が対象。4月に OSS としても公開。', src=['jp_gennai'], c=['ax']),
 dict(d='2026-05', a='モデル', t='Google I/O：Gemini Omni・Gemini 3.5 Flash', b='新しいモデルと、Gemini を中心にしたノート PC。', src=['g_2026'], c=['follow']),
 dict(d='2026-06-12', a='モデル', t='Anthropic が Fable 5 と Mythos 5 の提供を一時停止', b='6月9日に公開。米国政府の輸出管理の指示を受けて止め、6月30日の解除を経て7月1日に再開。', src=['a_fable'], c=['follow']),
 dict(d='2026-07-14', a='日本', t='人工知能基本計画（第Ⅱ期）を閣議決定', b='バーティカル AI とフィジカル AI に重点。', src=['jp_plan', 'jp_plan2'], c=['physical']),
 dict(d='2026-07-17', a='日本', t='改正個人情報保護法を公布', b='16歳未満・顔の特徴のデータ・委託先・統計作成等の特例など。施行は2年以内。', src=['jp_ppc8', 'jp_ppc8b'], c=['privacy']),
 dict(d='2026-07-27', a='政策と法令', t='EU の AI Omnibus が発効', b='高リスクの義務を2027年12月・2028年8月に延期。', src=['eu_omni', 'eu_aiacto'], c=['euact']),
 dict(d='2026-07-28', a='標準', t='MCP の新しい版（2026-07-28）', b='各要求に版と能力をのせる形に。sampling などは非推奨。', src=['mcp_arch'], c=['mcp']),
 dict(d='2026-07', a='製品', t='NotebookLM が Gemini Notebook に', b='資料をもとに答える道具の名前が変わる。', src=['g_2026'], c=['rag']),
 dict(d='2026-08-02', a='政策と法令', t='EU：AI 法の一般の適用・第50条の透明性', b='AI と話していることの表示などの義務。', src=['eu_hunton'], c=['euact', 'synthid']),
 dict(d='2026-09-03', a='モデル', t='OpenAI の GPT-6 Astra', b='まず限られた組織、数日で有料のプランと API へ。', src=['o_gpt6', 'ax_gpt6'], c=['llm']),
 dict(d='2026-09', a='モデル', t='Gemini 4 の始まり（Gemini Argon）', b='10月に Carbon、11月に Neon と Hydrogen、12月に Helium。', src=['g_2026'], c=['llm']),
 dict(d='2026-10-07', a='製品', t='ChatGPT に GPT-6 と Intelligent UI', b='会話の中に小さな画面を作って答える。', src=['yc_gpt6ui'], c=['follow']),
 dict(d='2026-10-20', a='日本', t='源内に「エージェントチャット」', b='対話で複数の作業を AI が自律的に進める機能を各府省庁に。', src=['jp_gennai2'], c=['agent']),
 dict(d='2026-10', a='製品', t='SynthID Detector を広く提供', b='AI が作った物を見分ける。', src=['g_2026'], c=['synthid']),
 dict(d='2026-12', a='モデル', t='OpenAI の GPT-6.3 Astra', b='12月の発表（金融向けの ChatGPT など）で使われている新しい版。', src=['o_fin63'], c=['llm']),
 dict(d='2026-12', a='モデル', t='Nano Banana 3（画像の編集がより正確に）', b='Google の画像生成の新しい版。', src=['g_2026'], c=['imgprompt']),
 dict(d='2027-04', a='日本', t='（予定）源内の本格利用', b='2027年度に本格的な利用を始める予定。', src=['jp_wp'], c=['ax']),
 dict(d='2027-12-02', a='政策と法令', t='（予定）EU：附属書III の高リスクの義務', b='採用・教育・信用などに使う AI。', src=['eu_aiacto'], c=['euact']),
 dict(d='2028-07', a='日本', t='（予定）改正個人情報保護法の施行（公布から2年以内）', b='日付は政令で決まる。', src=['jp_ppc8'], c=['privacy']),
 dict(d='2028-08-02', a='政策と法令', t='（予定）EU：製品に組み込む高リスクの義務', b='附属書I（医療機器・機械など）。', src=['eu_aiacto'], c=['euact']),
]
TL_AREAS = ['モデル', '製品', '標準', '政策と法令', '日本']

# ---------- 事例 ----------
CASES = [
 dict(id='x_pc', name='パナソニック コネクト（社内の AI アシスタント）', who='製造・IT', when='2023年2月〜',
   what='国内の全社員（約1万2千人）に社内の AI アシスタント「ConnectAI」を広げた。最初に「業務の生産性」「社員の AI のスキル」「シャドー AI のリスクを減らす」の3つの目標を決めた。',
   num=[['2023年6月〜2024年5月', '18.6万時間を削減、1回あたり約20分'], ['2025年度', '78.8万時間を削減（年間の総労働時間の3.4%）、利用は361万回']],
   learn=['目標を先に決め、数字で振り返る', '使い方が「聞く」から「頼む」へ。議事録・コード・提案書・設計書など個人の仕事で効果が大きい', '社内の固有の質問や正確さには、自社データの整備（コーパス）が要る', '16か月、情報漏えいや著作権の問題は起きていない（同社の発表）'],
   src=['pc_2024', 'pc_2026', 'pc_agent'], c=['ax', 'rag', 'eval']),
 dict(id='x_yk', name='横須賀市（自治体で最初に全庁で導入）', who='自治体', when='2023年4月〜',
   what='市長の指示から3週間ほどで、全職員が ChatGPT を使える環境を作った。職員には「うのみにしない」「文章をそのまま使わず、下書きに使う」と周知した。',
   num=[['2023-04-20', '全職員の利用を開始'], ['2025年', '市民向けに、24時間の傾聴相談・音声で会話する認知症予防の AI（東北大学と）']],
   learn=['「うそをつく AI」への心配には、インターネットと同じ使い方のルールで答えた', '内部の仕事から始め、市民サービスへ広げた'],
   src=['yk_mof', 'yk_2026'], c=['halluc', 'factcheck']),
 dict(id='x_gennai', name='デジタル庁 ガバメント AI「源内」', who='国', when='2026年度〜',
   what='政府職員が安全に生成 AI を使える基盤。2026年度に全府省庁の約18万人で大規模に試し、2027年度に本格利用の予定。OSS として公開し、国産の基盤モデルも試している。',
   num=[['2026-05-28', '約18万人の大規模実証を開始'], ['2026-10-20', 'エージェントチャットを各府省庁に導入']],
   learn=['「まず政府から」使い、分野ごとの AI の実装につなげる', '利活用とリスク管理を一体で進めるため、調達と利活用のガイドラインも作った（第2.0版 2026年6月）'],
   src=['jp_gennai', 'jp_gennai2', 'jp_wp'], c=['agent', 'ax', 'openmodel']),
]

# ---------- ツールの比較（確認日つき） ----------
TOOLS_AT = '2026-12-30'
TOOLS = [
 dict(id='chatgpt', name='ChatGPT', co='OpenAI',
   plans=[['Free', '無料'], ['Go', '$8（日本は月1,500円の報道）・広告あり'], ['Plus', '$20'], ['Pro', '$100・$200・$500'], ['Business', '1人 $25（年払い $20）、Premium $125（年払い $100）'], ['Enterprise', '営業に問い合わせ']],
   feat=['推論のモデル・deep research・Codex（コード）', 'Intelligent UI（会話の中に小さな画面）', 'Business は 1〜200席、月払いと年払い'],
   models='GPT-6 系（Astra・Sol・Luna など）', note='金額は米国の表示（BenchLM の確認 2026-12-28）。日本の金額と税は公式の画面で確かめる。',
   src=['p_chatgpt', 'p_chatgpt2', 'p_go_jp', 'o_gpt6']),
 dict(id='claude', name='Claude', co='Anthropic',
   plans=[['Free', '無料（5時間ごと・週ごとの上限）'], ['Pro', '$20（年払いは月$17）'], ['Max', '$100（Pro の5倍）'], ['Ultra', '$200（週の使用量が Pro の10倍）'], ['Team', '1人 $25（年払い $20）、Premium $125（年払い $100）'], ['Enterprise', '1席 $20＋使った分は API の料金']],
   feat=['Claude Code（コード）・プロジェクト・スキル', 'コネクタ（MCP）で外のサービスにつなぐ', 'Web 検索・ファイルの作成・会話をまたぐ記憶（Free から）'],
   models='Claude Fable・Opus・Sonnet・Haiku（5 系）', note='米ドル・税抜（公式の価格のページ）。',
   src=['p_claude', 'a_skills']),
 dict(id='gemini', name='Gemini', co='Google',
   plans=[['無料', 'Gemini アプリ'], ['Google AI Plus', '月1,200円'], ['Google AI Pro', '月2,900円'], ['Google AI Ultra 5x', '月14,500円（月払いのみ）'], ['Google AI Ultra 20x', '月32,000円']],
   feat=['Gem（自分専用の AI）・Gemini Notebook（資料にもとづく）', 'Nano Banana（画像の生成と編集）・Deep Research', 'Gmail・ドキュメントなど Google のアプリと連携'],
   models='Gemini 4 系（Argon など）・Gemini 3.x Flash', note='日本の金額は2026年5月の報道による。仕事の Workspace の契約では、内容を学習に使わないと Google は説明している。',
   src=['p_google', 'p_google2', 'g_2026', 'g_wsprivacy']),
 dict(id='copilot', name='Microsoft 365 Copilot', co='Microsoft',
   plans=[['Copilot Chat', 'Microsoft 365 にふくまれる（Web の情報・文の支援・分析）'], ['Microsoft 365 Copilot', '法人のアドオン（大企業向けは年払いで1人 月4,497円・税抜の解説あり）']],
   feat=['Word・Excel・PowerPoint・Outlook・Teams の中で使える', 'Agent Mode・Copilot Studio でエージェント', '2026年7月1日に商用の価格を改定'],
   models='（Microsoft の説明では Work IQ を土台に）', note='金額は契約・販売の形で変わる。公式と販売店で確かめる。',
   src=['p_ms', 'p_ms2', 'p_ms3']),
]
TOOLS_PICK = [
 ['仕事のメール・表・資料が Microsoft 365 にある', 'Microsoft 365 Copilot（会社が契約しているか確かめる）'],
 ['Gmail・ドライブ・Android を毎日使う', 'Gemini（Gem・Gemini Notebook・画像の Nano Banana）'],
 ['長い文書・コード・手順を任せたい', 'Claude（プロジェクト・スキル・Claude Code）や ChatGPT（Codex）'],
 ['まず無料で比べたい', '各社の無料のプランで、同じプロンプトを試して比べる'],
]

# ---------- 安全に使うチェック ----------
SAFE = [
 dict(k='before', t='入れる前', items=[
   ['会社が認めたサービス・アカウントで使っている', 'leak', 'pc_2024'],
   ['入れた内容が学習に使われない設定・契約か確かめた', 'leak', 'jp_ppc'],
   ['個人名・顧客名・連絡先を消すか「A社」「Bさん」に置きかえた', 'privacy', 'jp_ppc2'],
   ['社外秘・未公開の情報（数字・計画・設計）を入れていない', 'leak', 'owasp'],
   ['他人の作品をまねさせる指示（作家名・作品名・キャラクター名）を入れていない', 'copyright', 'jp_cr2'],
   ['Web やメールを読ませるなら、送信・支払い・削除は人の承認にした', 'inject', 'owasp']]),
 dict(k='after', t='出てきたあと', items=[
   ['数字・日付・固有名詞・URL を元の資料で確かめた', 'factcheck', 'g_mlcc_llm'],
   ['出典を実際に開いて、書いてあることを読んだ', 'ground', 'a_pbp'],
   ['法令・制度は官公庁の原文と日付で確かめた', 'law', 'jp_gl'],
   ['推測と事実を分けた（推測は推測と書いた）', 'halluc', 'a_pbp'],
   ['計算は表計算やコードで確かめた', 'ground', 'g_ps'],
   ['かたよった言い方・差別的な表現がないか読んだ', 'eval', 'g_mlcc_tune']]),
 dict(k='share', t='使う・公開する前', items=[
   ['既存の作品に似すぎていないか確かめた（画像は画像検索も）', 'copyright', 'jp_cr2'],
   ['自分の作品にしたいなら、人が手を加えた記録を残した', 'copyright', 'jp_cr2'],
   ['会社のルールに合わせて「AI で作成」を表示した', 'synthid', 'eu_hunton'],
   ['送る・公開する・消すは、人が最後に確かめた', 'excess', 'a_pbp'],
   ['何に使ったか・だれが確かめたかを記録した', 'eval', 'o_pe']]),
]

# ---------- 作り方（手順） ----------
HOWTO = [
 dict(id='h_gem', name='Gem を作る（Gemini）', lv='かんたん', time='15分', need='Google アカウント（作るのはパソコンなどの Web 版）',
   steps=['gemini.google.com を開き、「Gem を表示」から「Gem を作成」を選ぶ', '名前をつけ、指示を書く。指示は「役割・作業・背景・形」のいくつかを入れる（プロンプト作成の道具で作った文をそのまま使える）', '「Gemini で書き直す」で、指示をくわしくしてもらうこともできる', '必要なら「知識」にファイルを足す（マニュアル・用語集など。社外秘は入れない）', '右のプレビューで試す。プレビューだけでは保存されないので、最後に「保存」', 'スマホの Gemini アプリでも、作った Gem を使える'],
   tips=['共有すると、相手にも指示とファイルが見える', 'うまくいかない答えが出たら、その例と「こうしてほしい」を指示に足す'],
   src=['g_gem', 'g_gem2', 'g_gemshare'], c=['gem', 'sysprompt']),
 dict(id='h_claude', name='Claude のプロジェクトとスキルを使い分ける', lv='かんたん', time='20分', need='Claude のアカウント（スキルは有料のプランと、コードの実行の設定）',
   steps=['ずっと同じ資料を使う仕事は「プロジェクト」：資料と、プロジェクトの指示を入れる', 'どの会話でも同じ手順で作りたい仕事は「スキル」：手順を SKILL.md に書いたフォルダ', '外のサービスのデータを使う仕事は「コネクタ（MCP）」でつなぐ', 'アカウント全体の好み（口調・形）は「Instructions for Claude」に書く'],
   tips=['スキルと MCP は一緒に使える（MCP で道具、スキルで使い方）', 'Agent Skills は開かれた標準なので、同じ形をほかの AI でも使える'],
   src=['a_feat', 'a_skills', 'a_skillsdoc', 'a_skillsblog'], c=['skill', 'gem', 'mcp']),
 dict(id='h_rag', name='RAG をコードなしで試す', lv='ふつう', time='30分', need='Gemini（Gem の知識・Gemini Notebook）か Claude のプロジェクト',
   steps=['資料をそろえる：最新の版だけにし、古い版や重複をのぞく', '資料を Gem の知識・Gemini Notebook・Claude のプロジェクトに入れる', '答えがわかっている質問を5〜10個作る（評価の質問集）', '「資料にもとづいて答え、どの資料のどこかを示して。資料にないことは、わからないと答えて」と指示する', '答えと根拠の場所を、質問集の正解と比べる', 'まちがいが多い所は、資料の書き方（見出し・用語）を直す'],
   tips=['RAG の質は、AI より資料の整え方で決まることが多い', '社内の資料を入れる前に、会社のルールと共有の範囲を確かめる'],
   src=['a_gloss', 'g_gem2', 'g_2026', 'pc_2024'], c=['rag', 'eval', 'ground']),
 dict(id='h_mcp', name='MCP のしくみを試す（開発する人向け）', lv='むずかしい', time='1〜2時間', need='パソコン・プログラムの環境（Python か TypeScript など）',
   steps=['まず使う側で体験する：Claude などのアプリで、用意されたコネクタ（MCP サーバー）をつなぐ', '作るなら、公式の SDK を選ぶ', '道具（tool）を1つ作る：name・description（いつ使うか）・inputSchema（入力の形）をはっきり書く', 'MCP Inspector で、道具の一覧と呼び出しを試す', 'ホストのアプリにつなぎ、AI に使わせてみる', '権限は最小に：まず読むだけ。書く・送る道具は、確認を入れてから'],
   tips=['同じマシンなら stdio、リモートなら Streamable HTTP（認証は OAuth）', '道具の説明は、新人の開発者に書くように。まちがえにくい入力の形にする'],
   src=['mcp_arch', 'a_agents'], c=['mcp', 'tooluse', 'excess']),
 dict(id='h_pattern', name='仕事に合うエージェントの型を選ぶ', lv='ふつう', time='20分', need='なし（考え方）',
   steps=['まず1回のプロンプトで足りるかを試す（足りればそれで終わり）', '順番が決まった作業なら「プロンプトの連鎖」：目次→確認→本文', '入力の種類で処理が変わるなら「振り分け」', '速さや確かさがほしいなら「並列」（分割・多数決）', '作業の数が読めないなら「指揮者と作業者」', '良し悪しの基準があるなら「評価者と改善者」で直しをくり返す', '手順が読めない長い仕事だけ「自律のエージェント」。サンドボックスと承認を入れる'],
   tips=['単純に保つ・計画を見せる・道具の説明を丁寧に、の3原則'],
   src=['a_agents'], c=['agentpat', 'agent']),
 dict(id='h_auto', name='毎日の自動化（このツールのニュースのしくみ）', lv='ふつう', time='1時間', need='GitHub のアカウント（無料）',
   steps=['集める先を決める：各社・官公庁の公式の RSS・Atom（題名・日付・リンクだけを使い、本文は保存しない）', 'Python で RSS を読み、JSON に書くプログラムを作る（このツールの tools/fetch_news.py）', 'GitHub Actions の schedule（cron）で、毎日決まった時刻に動かし、変わったらコミットする', 'ページは JSON を読んで、日付ごとに並べる', '要約は、AI の予約タスクで毎朝、自分の言葉で書いて追加する'],
   tips=['cron は既定で UTC。混む時刻（毎時0分）はずらす', '公開リポジトリは60日活動がないと schedule が止まる（毎日のコミットがあれば動き続ける）', '取れなかった RSS は status.json で見える'],
   src=['gh_actions'], c=['follow', 'agentpat']),
]
