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

---

## Commit #6

feat: remove duplicate rows (#04)

内容

- 重複行削除機能（#04）実装
- 全列完全一致を基準に重複行を判定（利用者視点で最も直感的・安全な標準動作として採用）
- 重複件数を「重複行が◯件見つかりました／重複行はありませんでした」で表示
- 重複を除去したCSVを `deduped_〜.csv` として保存し、ダウンロードリンクを表示
- 新規エンドポイント `GET /csv/download/{filename}` を追加（パストラバーサル対策済み）
- CSV読み込み失敗時、原因（列数不一致の行番号など）を具体的に表示するよう改善
- アップロードページに対応CSV形式（単一テーブル・同一列数）の案内文を追加
- テスト用CSV（sample_test.csv）で重複検出・ダウンロードを動作確認済み
