# from fastapi import FastAPI
# from app.core.config import settings
# from app.api.health import router as health_router

# app = FastAPI(
#     title=settings.app_name,
#     debug=settings.debug
# )

# app.include_router(health_router)


# @app.get("/")
# def root():
#     return {"message": "FastAPI SaaS Backend running"}

from fastapi import FastAPI
from app.core.config import settings
from app.api.health import router as health_router
from app.repositories.user_repository import UserRepository

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

app.include_router(health_router)


@app.get("/test-firestore")
def test_firestore():
    repo = UserRepository()
    return {"status": "connected"}


