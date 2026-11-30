import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:123@localhost:5433/appdb")
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-key-change-me-in-production-123456")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    CELERY_BROKER: str = os.getenv("CELERY_BROKER", "redis://localhost:6379/0")

    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://newlxp.ru"
    ]

settings = Settings()