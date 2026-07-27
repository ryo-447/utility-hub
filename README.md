# Utility Hub

無料で使える便利なWebツールを開発・公開するプロジェクトです。

現在は第一弾として **CSV Utility v1.0** を公開しています。

---

## 🌐 Live Demo

**CSV Utility**

https://あなたのRenderのURL.onrender.com

CSV Upload

https://あなたのRenderのURL.onrender.com/csv/upload

---

## CSV Utilityについて

CSV Utility は、CSVファイルをブラウザ上で簡単に加工できる無料のWebツールです。

Excelで手間のかかるCSV編集作業を、インストール不要で素早く行えることを目的としています。

対応しているCSV形式

- 1行目がヘッダー
- 2行目以降がデータ
- すべて同じ列数

の単一テーブル形式です。

---

## 主な機能

- ✅ CSVファイルのアップロード
- ✅ CSVプレビュー表示（先頭5行）
- ✅ 重複行の削除
- ✅ 不要な列の削除
- ✅ 条件による行の絞り込み
- ✅ UTF-8 ⇔ Shift_JIS の文字コード変換

---

## 技術構成

|項目|内容|
|---|---|
|Framework|FastAPI|
|Template Engine|Jinja2|
|Data Processing|pandas|
|Frontend|HTML / CSS|
|Deployment|Render|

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

ブラウザでアクセスしてください。

トップページ

```
http://127.0.0.1:8000/
```

CSV Utility

```
http://127.0.0.1:8000/csv/upload
```

---

## ディレクトリ構成

```text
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

開発状況やロードマップは `docs/` にまとめています。

- ROADMAP.md
- CHANGELOG.md
- PROJECT_STATUS.md
- CONTRIBUTING.md
- PROMPT.md
- ARCHITECTURE.md

---

## Roadmap

現在公開中

- ✅ CSV Utility v1.0

開発予定

- 📄 PDF Utility
- 📦 JSON Utility
- 📊 Excel Utility
- 📝 Text Utility

---

## License

This project is licensed under the MIT License.