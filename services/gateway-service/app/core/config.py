from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Gateway Service"
    VERSION: str = "1.0.0"

settings = Settings()
