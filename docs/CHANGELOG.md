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

---

## Commit #6

feat: remove duplicate rows (#04)

内容

- 重複行削除機能（#04）実装
- 全列完全一致を基準に重複行を判定
- 重複件数の表示、重複削除後CSVのダウンロード機能を追加
- 新規エンドポイント `GET /csv/download/{filename}`（パストラバーサル対策済み）
- CSV読み込み失敗時、原因（列数不一致の行番号など）を具体的に表示するよう改善
- アップロードページに対応CSV形式の案内文を追加

---

## Commit #7

feat: delete columns (#06)

内容

- 列削除機能（#06）実装
- アップロード後、列名のチェックボックスから削除したい列を選択→実行の2段階UI
- 未選択時・全列削除しようとした場合のエラーハンドリング
- 削除後CSVを `cols_deleted_〜.csv` として保存しダウンロード可能に

---

## Commit #8

feat: filter rows (#07)

内容

- 行の絞り込み機能（#07）実装
- 対象列・条件（完全一致／部分一致）・値を指定して絞り込み
- 該当行のみのCSVを `filtered_〜.csv` として保存しダウンロード可能に
- 列未選択・値未入力・該当行なしをそれぞれエラーメッセージで案内
- #05 CSV Download（単体機能）は実施せず、加工結果のダウンロードとして#06・#07に統合する方針を決定

---

## Commit #9

feat: convert encoding (#08)

内容

- 文字コード変換機能（#08）実装
- UTF-8 / Shift_JIS の変換先を選択して実行
- 変換先未選択・変換不可能な文字（絵文字など）を含む場合のエラーハンドリング
- 変換後CSVを `encoded_〜.csv` として保存しダウンロード可能に
- CSV Utility の #02〜#08 全機能が完成

---

## Commit #10

docs: prepare v1.0 release

内容

- README.md新規作成（機能一覧・技術構成・セットアップ手順・フォルダ構成）
- requirements.txt整理（pip freezeで再生成、重複記載を解消）
- .gitignore確認（.venv/, __pycache__/, uploads/等の除外を確認）
- クリーンな状態からの起動最終確認
- README.mdの配置ミス（docs/配下）をプロジェクトルートへ修正
- CSV Utility v1.0 リリース

---

## 方針決定（コミットなし・戦略メモ）

v1.0リリース後、収益化・今後の開発方針について検討し、以下を決定：

- ターゲットを「一般のサラリーマン・会社員」に設定し、社内利用からの企業導入を狙う
- 収益モデルは「まず無料公開で月2〜3万円」を目指し、将来的に「個人利用は無料、商用・社内利用は有料ライセンス」の2階建てへ移行想定
- 7-Zip型の広告・寄付収益モデルは個人開発の副業としては再現性が低いと判断し不採用
- 有料化の訴求軸は機能制限ではなく、セキュリティ・データ管理（オンプレミス対応、データ自動削除など）
- 上記方針に伴い、次の開発対象をJSON Utilityから **PDF Utility** に変更（ターゲット層との相性・検索需要・セキュリティ訴求のしやすさを考慮）
- 複数ツールを別アプリに分離するかどうかを検討し、可用性・メンテナンス性の観点から「単一アプリ・単一デプロイのまま運用し、特定ツールが法人向けに大きく育った場合のみ将来分離を検討する」方針に決定

---

## トップページ改修（コミット未確定）

内容

- `main.py` の `FastAPI(title="CSV Utility")` を `FastAPI(title="Utility Hub")` に変更
- `index.html` を「CSV Utility専用ページ」から「Utility Hubの入口ページ」に変更
  （CSV Utilityへのリンクカード＋PDF Utilityの「近日公開」カードを表示）
- `style.css` にツールカード用のスタイルを追加
- TestClientで動作確認済み（未コミット）
- 次の作業として、PDF Utility着手前にグローバル例外ハンドラを追加する予定（1機能のバグでアプリ全体が落ちないようにするため）
