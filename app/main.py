from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="CSV Utility")

# 静的ファイル
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTMLテンプレート
templates = Jinja2Templates(directory="templates")


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )
from app.modules.csv_upload import router as csv_upload_router

app.include_router(csv_upload_router)
