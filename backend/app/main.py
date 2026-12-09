from fastapi import FastAPI

app = FastAPI(title="Cancer Support Platform")


@app.get("/health")
def health():
    return {"status": "ok"}

from app.auth import router as auth_router  # noqa: E402

app.include_router(auth_router)

from app.appointments import router as appointments_router  # noqa: E402

app.include_router(appointments_router)


from app.journal import router as journal_router  # noqa: E402

app.include_router(journal_router)
