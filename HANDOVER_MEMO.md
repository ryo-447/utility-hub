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

※ templates/・static/ は app/ 直下（Commit #4で移動済み）
※ uploads/ はデータのためプロジェクトルート直下のまま維持
※ main.py・csv_upload.py のパスは Path(__file__) 基準の絶対パス化済み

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
・動作確認済み

------------------------

Commit #5
feat: add csv preview (#03)

・CSV Preview機能（#03）実装
・アップロード後、先頭5行をテーブル表示
・pandasでCSV読み込み（UTF-8→Shift_JISフォールバック対応）
・動作確認済み

------------------------

Commit #6
feat: remove duplicate rows (#04)

・重複行削除機能（#04）実装
・全列完全一致を基準に重複判定（利用者視点で安全・直感的な標準動作として採用）
・重複件数の表示、重複削除後CSVのダウンロード機能（/csv/download/{filename}）を追加
・CSV読み込みエラー時、原因（列数不一致の行番号など）を具体的に表示するよう改善
・アップロードページに対応CSV形式の案内文を追加
・動作確認済み（テスト用CSV：sample_test.csv）

=========================================

■ 方針決定事項

・#05 CSV Download（単体でのダウンロード機能）は実施しないことに決定
　→ 加工なしのダウンロードはブラウザ標準機能で代替可能なため価値が低いと判断
　→ 「サーバー側で加工した結果をダウンロードできる」ことに価値がある、という整理のもと
　　 #06列削除・#07行フィルタそれぞれの中にダウンロード機能を組み込む方針に変更

=========================================

■ 次回作業

Project

CSV Utility

Version

v0.1

Feature

#06 列の削除（Delete Columns）

Commit

未定（Commit #7予定）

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
Current Feature：Remove Duplicate Rows (#04) — 完了
Last Commit：feat: remove duplicate rows (#04)
Today's Commit：未定
Estimated Time：未定
Completion：50%（CSV Utility 全8機能中4機能完了、#05は#06/#07に統合のため実質残り3機能）

=========================================
