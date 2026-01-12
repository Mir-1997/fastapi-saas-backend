from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "FastAPI SaaS Backend"
    environment: str = "development"
    debug: bool = True
    gcp_project: str | None = None



settings = Settings()
