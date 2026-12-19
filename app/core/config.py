from dataclasses import dataclass

import os
from dotenv import load_dotenv

load_dotenv()
@dataclass(frozen=True)
class Settings:
    TOKEN: str
    DATABASE_URL: str
    ADMIN_ID: int
def get_settings() -> Settings:
    token = os.getenv("BOT_TOKEN")
    db_url = os.getenv("DATABASE_URL")
    admin_id = os.getenv("ADMIN_ID")
    if not token or not db_url or not admin_id:
        raise ValueError("Не все пермененные окружения есть в .env")
    return Settings(
        TOKEN=token,
        DATABASE_URL=db_url,
        ADMIN_ID=int(admin_id),
    )

