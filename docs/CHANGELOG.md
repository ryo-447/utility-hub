# Changelog

## Commit #1

Initial project setup

内容

- Project created
- Git initialized
- FastAPI environment
- GitHub connected

---

## Commit #2

feat: create top page

内容

- Top page
- HTML
- CSS
- FastAPI routing

---

## Commit #3

feat: add csv upload

内容

- CSV Upload機能（#02）実装
- ファイル選択フォーム（csv_upload.html）
- uploadsフォルダへの保存処理（タイムスタンプ付きファイル名で衝突防止）
- 保存成功／エラーメッセージ表示
- 拡張子（.csv）チェック

---

## Commit #4

refactor: move templates/static under app/ for scalability

内容

- templates/・static/ を app/ 直下（app/templates, app/static）へ移動
- 今後複数ツールを追加する構成への準備
- main.py・csv_upload.py のテンプレート／静的ファイルパスを BASE_DIR（Path(__file__)基準）による絶対パス化に修正（カレントディレクトリ非依存）
- uploads/ はデータのためプロジェクトルート直下に維持
- 動作確認：トップページ／CSVアップロード／静的ファイル表示／uploadsへの保存、すべて問題なし

---

## Commit #5

feat: add csv preview (#03)

内容

- CSV Preview機能（#03）実装
- アップロード成功時、先頭5行をテーブル表示
- pandasでCSV読み込み（UTF-8→Shift_JISのフォールバック対応）
- 空ファイル・読み込みエラー時のエラーメッセージ表示
- テーブル用CSSスタイル追加
- 動作確認：CSVアップロード後にプレビュー表示されることを確認済み
