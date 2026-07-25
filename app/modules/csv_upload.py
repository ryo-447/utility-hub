import shutil
from datetime import datetime
from pathlib import Path

import pandas as pd
from fastapi import APIRouter, File, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/csv", tags=["csv"])

# app/modules/csv_upload.py から見て app/ ディレクトリ
APP_DIR = Path(__file__).resolve().parent.parent
# app/ の一つ上（プロジェクトルート）
PROJECT_ROOT = APP_DIR.parent

templates = Jinja2Templates(directory=APP_DIR / "templates")

# uploads/ はソースコードではなくデータなのでプロジェクトルート直下に維持
UPLOAD_DIR = PROJECT_ROOT / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

PREVIEW_ROWS = 5


def read_csv_preview(path: Path):
    """先頭数行を読み込む。UTF-8で失敗したらShift_JISでリトライ。"""
    for encoding in ("utf-8-sig", "shift_jis"):
        try:
            df = pd.read_csv(path, encoding=encoding, nrows=PREVIEW_ROWS)
            return df, None
        except UnicodeDecodeError:
            continue
        except pd.errors.EmptyDataError:
            return None, "CSVファイルが空です。"
        except Exception:
            return None, "CSVの読み込みに失敗しました。ファイル形式を確認してください。"
    return None, "文字コードを判定できませんでした（UTF-8 / Shift_JISのみ対応）。"


@router.get("/upload", response_class=HTMLResponse)
async def upload_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            "message": None,
            "success": None,
            "columns": None,
            "rows": None,
            "preview_error": None,
        },
    )


@router.post("/upload", response_class=HTMLResponse)
async def upload_csv(request: Request, file: UploadFile = File(...)):
    base_context = {"columns": None, "rows": None, "preview_error": None}

    if not file.filename.lower().endswith(".csv"):
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **base_context,
                "message": "CSVファイルを選択してください（.csv拡張子のみ対応）。",
                "success": False,
            },
        )

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = f"{timestamp}_{file.filename}"
    save_path = UPLOAD_DIR / safe_name

    with save_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    df, preview_error = read_csv_preview(save_path)

    columns = df.columns.tolist() if df is not None else None
    rows = df.values.tolist() if df is not None else None

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            "message": f"保存に成功しました：{safe_name}",
            "success": True,
            "columns": columns,
            "rows": rows,
            "preview_error": preview_error,
        },
    )
