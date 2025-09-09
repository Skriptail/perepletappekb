from dotenv import load_dotenv
from typing import List
import os
from pydantic_settings import BaseSettings

env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)
class Settings(BaseSettings):
    # URL для подключения к базе данных
    DATABASE_URL: str = "postgresql+asyncpg://admin:Kislotnica33!@176.98.178.218:5432/perepletspbdb"

    # Токен вашего Telegram-бота – его нужно указать через переменные окружения
    TELEGRAM_BOT_TOKEN: str
    ADMIN_IDS: List[int]
    FRONT_SITE: str = "http://localhost:8000"
    # JWT настройки
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60  # время жизни токена в минутах
    TG_API_SITE: str
    AXLE_TOKEN: str
    class Config:
        env_file = env_path  # переменные окружения берутся из файла .env

    def get_webhook_url(self) -> str:
        """Возвращает URL вебхука с кодированием специальных символов."""
        return f"{self.FRONT_SITE}/webhook"

    def get_tg_api_url(self) -> str:
        """Возвращает URL вебхука с кодированием специальных символов."""
        return f"{self.TG_API_SITE}/bot{self.TELEGRAM_BOT_TOKEN}"


settings = Settings()
print("Наталья морская пехота, стартуем!!")