import shutil
from datetime import datetime
from pathlib import Path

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


@router.get("/upload", response_class=HTMLResponse)
async def upload_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={"message": None, "success": None},
    )


@router.post("/upload", response_class=HTMLResponse)
async def upload_csv(request: Request, file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        return templates.TemplateResponse(
            request=request,
            name="csv_upload.html",
            context={
                "message": "CSVファイルを選択してください（.csv拡張子のみ対応）。",
                "success": False,
            },
        )

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = f"{timestamp}_{file.filename}"
    save_path = UPLOAD_DIR / safe_name

    with save_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return templates.TemplateResponse(
        request=request,
        name="csv_upload.html",
        context={
            "message": f"保存に成功しました：{safe_name}",
            "success": True,
        },
    )
