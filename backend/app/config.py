from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "FastAPI_september"
    debug: bool = True
    database_url = "sqlite: ///./block.db"
    cors_origins: list = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ]

    static_dir: str = "static"
    images_dir: str = "static/images"

    model_config = SettingsConfigDict(env_file=".env")

    # DATABASE_URL: str

settings = Settings()
