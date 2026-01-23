from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "september"
    debug: bool = True
    database_url: str = "sqlite:///./block.db"
    cors_origin: list = [
        "http:/localhost:5000",
        "http:/localhost:3000",
        "http:/127.0.0.1:5000",
        "http:/127.0.0.1:3000",
    ] 
    static_dir: str = "static"
    image_dir: str = "static/images"

    class Congig:
        env_file = ".env"

settings = Settings()



