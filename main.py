from fastapi import FastAPI
from api.routes.generate import router as generate_router
from api.routes.search import router as search_router
from config.settings import settings

app = FastAPI(title=settings.app_name, version="1.0.0")

app.include_router(generate_router)
app.include_router(search_router)


@app.get("/")
def health():
    return {"status": "ok", "app": settings.app_name}


# Run: uvicorn main:app --reload
