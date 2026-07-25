import shutil
from datetime import datetime
from pathlib import Path

import pandas as pd
from fastapi import APIRouter, File, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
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
DEDUP_PREFIX = "deduped_"


def read_csv_full(path: Path):
    """CSV全体を読み込む。UTF-8で失敗したらShift_JISでリトライ。

    対応形式：1行目がヘッダー、以降すべての行が同じ列数のシンプルな単一テーブルCSV。
    """
    last_encoding_error = False

    for encoding in ("utf-8-sig", "shift_jis"):
        try:
            df = pd.read_csv(path, encoding=encoding)
            return df, None
        except UnicodeDecodeError:
            last_encoding_error = True
            continue
        except pd.errors.EmptyDataError:
            return None, "CSVファイルが空です。"
        except pd.errors.ParserError as e:
            # 例: "Error tokenizing data. C error: Expected 2 fields in line 14, saw 24"
            return None, (
                "行によって列数が異なるため読み込めませんでした"
                f"（詳細：{e}）。"
                "1行目をヘッダーとし、以降すべての行が同じ列数になっている"
                "シンプルな表形式のCSVをご利用ください。"
            )
        except Exception:
            return None, "CSVの読み込みに失敗しました。ファイル形式を確認してください。"

    if last_encoding_error:
        return None, "文字コードを判定できませんでした（UTF-8 / Shift_JISのみ対応）。"
    return None, "CSVの読み込みに失敗しました。ファイル形式を確認してください。"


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
            "duplicate_count": None,
            "dedup_filename": None,
        },
    )


@router.post("/upload", response_class=HTMLResponse)
async def upload_csv(request: Request, file: UploadFile = File(...)):
    base_context = {
        "columns": None,
        "rows": None,
        "preview_error": None,
        "duplicate_count": None,
        "dedup_filename": None,
    }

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

    df, preview_error = read_csv_full(save_path)

    columns = None
    rows = None
    duplicate_count = None
    dedup_filename = None

    if df is not None:
        columns = df.columns.tolist()
        rows = df.head(PREVIEW_ROWS).values.tolist()

        duplicate_count = int(df.duplicated().sum())
        if duplicate_count > 0:
            deduped_df = df.drop_duplicates()
            dedup_filename = f"{DEDUP_PREFIX}{safe_name}"
            deduped_df.to_csv(UPLOAD_DIR / dedup_filename, index=False, encoding="utf-8-sig")

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            "message": f"保存に成功しました：{safe_name}",
            "success": True,
            "columns": columns,
            "rows": rows,
            "preview_error": preview_error,
            "duplicate_count": duplicate_count,
            "dedup_filename": dedup_filename,
        },
    )


@router.get("/download/{filename}")
async def download_csv(filename: str):
    # パストラバーサル対策：ファイル名のみを許可し、UPLOAD_DIR配下のファイルに限定する
    candidate = (UPLOAD_DIR / filename).resolve()
    if candidate.parent != UPLOAD_DIR.resolve() or not candidate.is_file():
        raise HTTPException(status_code=404, detail="ファイルが見つかりません。")

    return FileResponse(
        path=candidate,
        media_type="text/csv",
        filename=filename,
    )
