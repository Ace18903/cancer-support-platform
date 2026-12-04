from fastapi import FastAPI

app = FastAPI(title="Cancer Support Platform")


@app.get("/health")
def health():
    return {"status": "ok"}

from app.auth import router as auth_router  # noqa: E402

app.include_router(auth_router)
