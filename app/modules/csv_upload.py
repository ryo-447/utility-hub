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
COLUMNS_DELETED_PREFIX = "cols_deleted_"
FILTERED_PREFIX = "filtered_"
ENCODED_PREFIX = "encoded_"

# 変換先として許可する文字コード（フォームのvalue → pandasに渡すエンコーディング名）
ALLOWED_OUTPUT_ENCODINGS = {
    "utf-8-sig": "UTF-8",
    "shift_jis": "Shift_JIS",
}

EMPTY_CONTEXT = {
    "columns": None,
    "rows": None,
    "preview_error": None,
    "duplicate_count": None,
    "dedup_filename": None,
    "current_filename": None,
    "column_delete_message": None,
    "column_delete_error": None,
    "column_delete_filename": None,
    "filter_message": None,
    "filter_error": None,
    "filter_filename": None,
    "encoding_message": None,
    "encoding_error": None,
    "encoding_filename": None,
}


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


def resolve_upload_file(filename: str) -> Path:
    """uploads/配下のファイルのみを許可し、パストラバーサルを防ぐ。"""
    candidate = (UPLOAD_DIR / filename).resolve()
    if candidate.parent != UPLOAD_DIR.resolve() or not candidate.is_file():
        raise HTTPException(status_code=404, detail="ファイルが見つかりません。")
    return candidate


@router.get("/upload", response_class=HTMLResponse)
async def upload_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={**EMPTY_CONTEXT, "message": None, "success": None},
    )


@router.post("/upload", response_class=HTMLResponse)
async def upload_csv(request: Request, file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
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
    current_filename = None

    if df is not None:
        columns = df.columns.tolist()
        rows = df.head(PREVIEW_ROWS).values.tolist()
        current_filename = safe_name

        duplicate_count = int(df.duplicated().sum())
        if duplicate_count > 0:
            deduped_df = df.drop_duplicates()
            dedup_filename = f"{DEDUP_PREFIX}{safe_name}"
            deduped_df.to_csv(UPLOAD_DIR / dedup_filename, index=False, encoding="utf-8-sig")

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            **EMPTY_CONTEXT,
            "message": f"保存に成功しました：{safe_name}",
            "success": True,
            "columns": columns,
            "rows": rows,
            "preview_error": preview_error,
            "duplicate_count": duplicate_count,
            "dedup_filename": dedup_filename,
            "current_filename": current_filename,
        },
    )


@router.post("/columns/delete", response_class=HTMLResponse)
async def delete_columns(request: Request):
    form = await request.form()
    filename = form.get("filename")
    selected_columns = form.getlist("columns")

    if not filename:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "column_delete_error": "対象のファイルが見つかりません。もう一度アップロードしてください。",
            },
        )

    save_path = resolve_upload_file(filename)
    df, read_error = read_csv_full(save_path)

    if df is None:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "column_delete_error": read_error or "CSVの読み込みに失敗しました。",
            },
        )

    if not selected_columns:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "columns": df.columns.tolist(),
                "rows": df.head(PREVIEW_ROWS).values.tolist(),
                "current_filename": filename,
                "column_delete_error": "削除する列を選択してください。",
            },
        )

    remaining_columns = [c for c in df.columns if c not in selected_columns]
    if not remaining_columns:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "columns": df.columns.tolist(),
                "rows": df.head(PREVIEW_ROWS).values.tolist(),
                "current_filename": filename,
                "column_delete_error": "全ての列を削除することはできません。少なくとも1列は残してください。",
            },
        )

    result_df = df.drop(columns=selected_columns)
    result_filename = f"{COLUMNS_DELETED_PREFIX}{filename}"
    result_df.to_csv(UPLOAD_DIR / result_filename, index=False, encoding="utf-8-sig")

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            **EMPTY_CONTEXT,
            "columns": result_df.columns.tolist(),
            "rows": result_df.head(PREVIEW_ROWS).values.tolist(),
            "current_filename": result_filename,
            "column_delete_message": f"選択した列（{'、'.join(selected_columns)}）を削除しました。",
            "column_delete_filename": result_filename,
        },
    )


@router.post("/rows/filter", response_class=HTMLResponse)
async def filter_rows(request: Request):
    form = await request.form()
    filename = form.get("filename")
    column = form.get("column")
    operator = form.get("operator")  # "exact" または "contains"
    value = form.get("value", "")

    if not filename:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "filter_error": "対象のファイルが見つかりません。もう一度アップロードしてください。",
            },
        )

    save_path = resolve_upload_file(filename)
    df, read_error = read_csv_full(save_path)

    if df is None:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "filter_error": read_error or "CSVの読み込みに失敗しました。",
            },
        )

    fallback_context = {
        "columns": df.columns.tolist(),
        "rows": df.head(PREVIEW_ROWS).values.tolist(),
        "current_filename": filename,
    }

    if not column or column not in df.columns:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                **fallback_context,
                "filter_error": "フィルタする列を選択してください。",
            },
        )

    if not value:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                **fallback_context,
                "filter_error": "条件値を入力してください。",
            },
        )

    column_as_str = df[column].astype(str)
    if operator == "contains":
        mask = column_as_str.str.contains(value, na=False)
        operator_label = "を含む"
    else:
        mask = column_as_str == value
        operator_label = "と一致する"

    result_df = df[mask]

    if result_df.empty:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                **fallback_context,
                "filter_error": f"「{column}」が「{value}」{operator_label}行は見つかりませんでした。",
            },
        )

    result_filename = f"{FILTERED_PREFIX}{filename}"
    result_df.to_csv(UPLOAD_DIR / result_filename, index=False, encoding="utf-8-sig")

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            **EMPTY_CONTEXT,
            "columns": result_df.columns.tolist(),
            "rows": result_df.head(PREVIEW_ROWS).values.tolist(),
            "current_filename": result_filename,
            "filter_message": f"「{column}」が「{value}」{operator_label}行を{len(result_df)}件抽出しました。",
            "filter_filename": result_filename,
        },
    )


@router.post("/encoding/convert", response_class=HTMLResponse)
async def convert_encoding(request: Request):
    form = await request.form()
    filename = form.get("filename")
    target_encoding = form.get("target_encoding")

    if not filename:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "encoding_error": "対象のファイルが見つかりません。もう一度アップロードしてください。",
            },
        )

    save_path = resolve_upload_file(filename)
    df, read_error = read_csv_full(save_path)

    if df is None:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                "encoding_error": read_error or "CSVの読み込みに失敗しました。",
            },
        )

    fallback_context = {
        "columns": df.columns.tolist(),
        "rows": df.head(PREVIEW_ROWS).values.tolist(),
        "current_filename": filename,
    }

    if target_encoding not in ALLOWED_OUTPUT_ENCODINGS:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                **fallback_context,
                "encoding_error": "変換先の文字コードを選択してください。",
            },
        )

    encoding_label = ALLOWED_OUTPUT_ENCODINGS[target_encoding]

    try:
        result_filename = f"{ENCODED_PREFIX}{filename}"
        df.to_csv(UPLOAD_DIR / result_filename, index=False, encoding=target_encoding)
    except UnicodeEncodeError:
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                **EMPTY_CONTEXT,
                **fallback_context,
                "encoding_error": (
                    f"{encoding_label}に変換できない文字が含まれているため変換できませんでした。"
                ),
            },
        )

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            **EMPTY_CONTEXT,
            **fallback_context,
            "encoding_message": f"{encoding_label}に変換しました。",
            "encoding_filename": result_filename,
        },
    )


@router.get("/download/{filename}")
async def download_csv(filename: str):
    candidate = resolve_upload_file(filename)
    return FileResponse(
        path=candidate,
        media_type="text/csv",
        filename=filename,
    )
