from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./lms.db"
    JWT_SECRET: str = "dev-secret"
    JWT_ALGORITHM: str = "HS256"

settings = Settings()
