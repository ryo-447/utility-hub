=========================================
Utility Hub 開発引継ぎメモ
=========================================

■ プロジェクト概要

Project：Utility Hub

目的：
AIを活用して3日以内で作れる便利ツールを量産する。
まずは無料公開の状態で月2〜3万円の利益を出せるようにし、その後スケールさせる。

基本方針

・AI3日ルール
・MVPを最優先
・1チャット = 1コミット
・1コミット = 1機能
・完成より公開
・公開より継続

=========================================

■ 事業戦略（v1.0リリース後に決定）

ターゲット
・一般のサラリーマン・会社員（社内で広まり、企業導入されることを狙う）
・エンジニア・開発者向けツール（JSON等）は優先度を下げる

収益モデル
・まずは無料公開で月2〜3万円の利益を目指す
・将来的には「個人利用は無料、商用・社内利用は有料ライセンス」の2階建てモデルへ移行想定
・7-Zipのような広告・寄付収益モデルは個人開発の副業としては再現性が低いと判断し、不採用
・有料化の訴求軸は機能制限ではなく、セキュリティ・データ管理
　（オンプレミス対応、アップロードデータの自動削除など）

上記戦略に基づき、次の開発対象をJSON UtilityからPDF Utilityに変更した
（PDF/Excelは会社員全般が日常的に扱い検索需要も大きい。JSON/Markdownはエンジニア寄りで
　広告収益・企業導入いずれとも相性が悪いため優先度を下げた）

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

uploads/（Git管理外）

tests/

README.md（プロジェクトルート直下）
requirements.txt

※ PDF Utility着手時は app/modules/pdf_utility.py・app/templates/pdf_utility.html を追加し、
　main.py に app.include_router(pdf_utility_router) を1行追加する形で拡張する想定
　（CSV Utility向けに整理済みの構成にそのまま乗せられる）

=========================================

■ 完了済み（CSV Utility v1.0 リリース済み）

Commit #1〜#3：初期セットアップ、トップページ、CSVアップロード（#02）

Commit #4：refactor: move templates/static under app/ for scalability

Commit #5：feat: add csv preview (#03)

Commit #6：feat: remove duplicate rows (#04)

Commit #7：feat: delete columns (#06)

Commit #8：feat: filter rows (#07)

Commit #9：feat: convert encoding (#08)
　→ CSV Utility 全機能（#02〜#08）完成

Commit #10：docs: prepare v1.0 release
　→ README.md作成、requirements.txt整理、.gitignore確認、起動最終確認
　→ CSV Utility v1.0 リリース

=========================================

■ 方針決定事項

・#05 CSV Download（単体でのダウンロード機能）は実施しないことに決定
　→ 加工なしのダウンロードはブラウザ標準機能で代替可能なため価値が低いと判断
　→ 「サーバー側で加工した結果をダウンロードできる」ことに価値がある、という整理のもと
　　 #06列削除・#07行フィルタそれぞれの中にダウンロード機能を組み込む方針に変更

・機能の仕様に迷った際は「エンジニアや自力で調べられる人は使わない」ことを前提に、
　誰でも迷わず使える／入力ミスが起きにくいシンプルな設計を優先する方針
　（例：列削除は列名を手入力させずチェックボックスで選択させる、
　　フィルタ条件はAND/OR等の複雑な組み合わせに対応しない、など）

・事業戦略として「個人無料・商用有料ライセンス」の2階建てモデルを軸とし、
　次の開発対象をPDF Utilityに変更（詳細は上記「事業戦略」参照）

=========================================

■ 次回作業

Project

PDF Utility（新規）

Version

v0.1（未着手）

Feature

未定（候補：PDF Upload、PDF結合、PDF分割、ページ削除・並び替え、PDF圧縮、
パスワード設定・解除、PDF⇔画像変換）

Commit

未定（Commit #11予定）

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
Version：CSV Utility v1.0（リリース済み）／PDF Utility v0.1（新規着手）
Current Feature：未定（PDF Utility着手前）
Last Commit：docs: prepare v1.0 release
Today's Commit：未定
Estimated Time：未定
Completion：CSV Utility 100%／PDF Utility 0%（要件定義前）

=========================================
