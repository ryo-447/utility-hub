from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.modules.csv_upload import router as csv_upload_router

# app/ ディレクトリを基準にする（実行時のカレントディレクトリに依存しない）
BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Utility Hub")

# 静的ファイル（app/static）
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# HTMLテンプレート（app/templates）
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )


app.include_router(csv_upload_router)
