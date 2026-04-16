import os
from dotenv import load_dotenv

# 根據 APP_ENV 載入不同的 .env 檔
env = os.getenv("APP_ENV", "staging")
load_dotenv(f".env.{env}")

class Settings:
    APP_ENV: str = os.getenv("APP_ENV", "staging")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key")
    DEBUG: bool = os.getenv("DEBUG", "true").lower() == "true"

settings = Settings()