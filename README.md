# AI_study_tool

AI学習ツール（作成中）

- `tools/fetch_news.py`：各社・官公庁などの公式の発表の RSS・Atom から、題名・日付・リンクだけを集める（本文は保存しない）。
- `.github/workflows/news.yml`：毎日 6:17 と 18:17（日本時間）に集めて、`news/items.json` を更新する。
- `tools/feeds.json`：集める先の一覧。
