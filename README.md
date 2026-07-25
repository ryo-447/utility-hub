# Utility Hub

CSVをブラウザ上で簡単に加工できる無料のWebツール集です。

現在は第一弾として **CSV Utility v1.0** を公開しています。

主な機能

- ✅ CSVファイルのアップロード
- ✅ CSVプレビュー表示
- ✅ 重複行の削除
- ✅ 不要な列の削除
- ✅ 条件による行の絞り込み
- ✅ UTF-8 ⇔ Shift_JIS の文字コード変換

---

## CSV Utility について

CSV Utility は、CSVファイルをインストール不要で簡単に加工できるWebツールです。

Excelでは手間のかかるCSV編集作業を、ブラウザ上で素早く行えることを目的としています。

現在対応しているCSVは、

- 1行目がヘッダー
- 2行目以降がデータ
- すべて同じ列数

の単一テーブル形式です。

---

## 主な機能

### 1. CSVアップロード

CSVファイルをアップロードします。

### 2. プレビュー表示

アップロードしたCSVの先頭5行を表示します。

### 3. 重複行の削除

完全一致する重複行を削除し、新しいCSVとしてダウンロードできます。

### 4. 列の削除

不要な列をチェックボックスで選択して削除できます。

### 5. 行の絞り込み

指定した列について

- 完全一致
- 部分一致

でデータを抽出できます。

### 6. 文字コード変換

以下の文字コードに対応しています。

- UTF-8
- Shift_JIS

Excelで発生しやすい文字化け対策として利用できます。

---

## 技術構成

|項目|内容|
|---|---|
|Framework|FastAPI|
|Template Engine|Jinja2|
|Data Processing|pandas|
|Frontend|HTML / CSS|
|Deploy|Render（予定）|

---

## セットアップ

```bash
git clone https://github.com/ryo-447/utility-hub.git

cd utility-hub

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

---

## 起動方法

```bash
source .venv/bin/activate

uvicorn app.main:app --reload
```

ブラウザでアクセスします。

```
http://127.0.0.1:8000/
```

CSV Utility

```
http://127.0.0.1:8000/csv/upload
```

---

## ディレクトリ構成

```
utility-hub/

├── app/
│   ├── main.py
│   ├── modules/
│   │   └── csv_upload.py
│   ├── templates/
│   │   ├── index.html
│   │   └── csv_upload.html
│   └── static/
│       └── style.css
│
├── uploads/
├── outputs/
├── docs/
├── tests/
├── requirements.txt
└── README.md
```

---

## 開発ドキュメント

開発状況は `docs/` にまとめています。

- ROADMAP.md
- CHANGELOG.md
- PROJECT_STATUS.md
- CONTRIBUTING.md
- PROMPT.md
- ARCHITECTURE.md

---

## 今後の予定

Utility Hub は「AIを活用し、3日以内で便利なWebツールを開発する」ことをコンセプトにしています。

現在予定しているツール

- CSV Utility 改良版
- PDF Utility
- JSON Utility
- Excel Utility
- Text Utility

---

## ライセンス

MIT License

このプロジェクトは MIT License のもとで公開されています。
