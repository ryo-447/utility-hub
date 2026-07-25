# Utility Hub

AIを活用し、3日以内で作れる便利なWebツールを量産していくプロジェクトです。
第一弾として、CSVファイルをブラウザ上で手軽に加工できる **CSV Utility (v1.0)** を提供しています。

## CSV Utility でできること

1. **CSVアップロード** — CSVファイルをアップロードして保存
2. **プレビュー表示** — アップロード直後に先頭5行を自動でテーブル表示
3. **重複行の削除** — 全列が完全に一致する行を検出し、削除後のCSVをダウンロード
4. **列の削除** — 不要な列をチェックボックスで選んで削除
5. **行の絞り込み** — 指定した列の値が「一致する」「含む」行だけを抽出
6. **文字コード変換** — UTF-8 ⇔ Shift_JIS に変換してダウンロード（Excelでの文字化け対策）

対応しているCSVは「1行目がヘッダー、2行目以降はすべて同じ列数」のシンプルな単一テーブル形式です。

## 技術構成

| 項目 | 内容 |
|---|---|
| フレームワーク | FastAPI |
| テンプレート | Jinja2 |
| データ処理 | pandas |
| フロントエンド | HTML / CSS |
| デプロイ先 | Render |

## セットアップ

```bash
git clone https://github.com/ryo-447/utility-hub.git
cd utility-hub

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## 起動方法

```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

ブラウザで以下にアクセスしてください。

- トップページ： http://127.0.0.1:8000/
- CSV Utility： http://127.0.0.1:8000/csv/upload

## フォルダ構成

```
utility-hub/
  app/
    main.py
    modules/
      csv_upload.py
    templates/
      index.html
      csv_upload.html
    static/
      style.css
  uploads/        # アップロード・加工後のCSVの保存先（Git管理外）
  docs/           # 開発ドキュメント（ROADMAP / CHANGELOG など）
  tests/
  requirements.txt
```

## 開発ドキュメント

開発の背景・進捗・今後の計画は `docs/` 配下を参照してください。

- [`docs/ROADMAP.md`](docs/ROADMAP.md) — 実装予定・実装済み機能の一覧
- [`docs/CHANGELOG.md`](docs/CHANGELOG.md) — コミットごとの変更履歴
- [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md) — 現在の開発ステータス
- [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) — 開発ルール（1コミット=1機能、AI 3日ルールなど）

## ライセンス

未定
