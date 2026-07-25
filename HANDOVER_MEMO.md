=========================================
Utility Hub 開発引継ぎメモ
=========================================

■ プロジェクト概要

Project：Utility Hub

目的：
AIを活用して3日以内で作れる便利ツールを量産する。
まずは月5〜10万円の副収入を目標とし、その後スケールさせる。

基本方針

・AI3日ルール
・MVPを最優先
・1チャット = 1コミット
・1コミット = 1機能
・完成より公開
・公開より継続

=========================================

■ 現在の開発環境

OS
macOS

Editor
VSCode

Language
Python 3.12

Framework
FastAPI

Template
Jinja2

Version Control
Git

Remote
GitHub

仮想環境

.venv

=========================================

■ 現在のフォルダ構成

utility-hub/

app/
    __init__.py
    main.py
    modules/
        __init__.py
        csv_upload.py
    templates/
        index.html
        csv_upload.html
    static/
        style.css

docs/
    ARCHITECTURE.md
    CHANGELOG.md
    CONTRIBUTING.md
    PROJECT_STATUS.md
    PROMPT.md
    ROADMAP.md

uploads/

tests/

README.md
requirements.txt

※ Commit #4にて templates/・static/ を app/ 直下へ移動済み（旧構成ではプロジェクトルート直下だった）
※ uploads/ はデータ（ユーザーアップロードファイル）のため、app/ には含めずプロジェクトルート直下のまま維持
※ main.py・csv_upload.py のテンプレート／静的ファイルパスは Path(__file__) 基準の絶対パス化済み（実行時カレントディレクトリに依存しない）

=========================================

■ 完了済み

Commit #1
Initial project setup

・Git
・GitHub
・FastAPI
・Python環境

------------------------

Commit #2
feat: create top page

・トップページ
・HTML
・CSS
・FastAPI起動確認

------------------------

Commit #3
feat: add csv upload

・CSV Upload機能（#02）実装
・ファイル選択フォーム（csv_upload.html）
・uploadsフォルダへの保存処理（タイムスタンプ付きファイル名で衝突防止）
・保存成功／エラーメッセージ表示
・拡張子（.csv）チェック

------------------------

Commit #4
refactor: move templates/static under app/ for scalability

・templates/・static/ を app/ 直下へ移動（今後の複数ツール追加に備えた構成整理）
・main.py・csv_upload.py のパスを BASE_DIR（Path(__file__)基準）による絶対パス化に修正
・uploads/ はプロジェクトルート直下に維持
・動作確認済み（トップページ／アップロード／静的ファイル／uploads保存）

------------------------

Commit #5
feat: add csv preview (#03)

・CSV Preview機能（#03）実装
・アップロード成功後、先頭5行をテーブル表示
・pandasでCSV読み込み（UTF-8→Shift_JISフォールバック対応）
・空ファイル／読み込みエラー時のエラーメッセージ表示
・動作確認済み

=========================================

■ 次回作業

Project

CSV Utility

Version

v0.1

Feature

#04 重複行の削除（候補）

候補：
・重複行の削除（Remove Duplicate Rows）
・CSVダウンロード（#05）
・列の削除（#06）

Commit

未定（Commit #6予定）

完了条件

未定（Feature決定後に定義）

=========================================

■ 毎回の作業

① VSCodeを開く

② source .venv/bin/activate

③ uvicorn app.main:app --reload

④ 開発

⑤ ブラウザ確認（http://127.0.0.1:8000/ ）

⑥ Ctrl+C

⑦ git status

⑧ git add .

⑨ git commit

⑩ git push

=========================================

■ ChatGPT/Claudeへの依頼

このプロジェクトを再開します。

以下を実施してください。

① PROJECT_STATUS.md確認

② ROADMAP.md確認

③ CHANGELOG.md確認

④ 今日作る機能を整理

⑤ 開発ダッシュボード表示

⑥ 要件定義

⑦ コード作成

⑧ 動作確認

⑨ Commit

⑩ Push

コードは必ずコピペ可能な形で提示してください。

=========================================

■ 開発ダッシュボード（毎回更新）

Project：Utility Hub
Version：v0.1
Current Feature：CSV Preview (#03) — 完了
Last Commit：feat: add csv preview (#03)
Today's Commit：未定
Estimated Time：未定
Completion：37.5%（CSV Utility 全8機能中3機能完了）

=========================================
