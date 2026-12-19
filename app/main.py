import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import SimpleEventIsolation

from app.bot.middelwares import DatabaseMiddleware
from app.bot.user import router as user_router
from app.bot.admin import router as admin_router
from app.core.config import get_settings
from app.models.base import Base
from app.db.sessions import engine
settings = get_settings()

async def main():
    Base.metadata.create_all(bind=engine)
    bot = Bot(token=settings.TOKEN)
    dp = Dispatcher(
        events_isolation=SimpleEventIsolation(),
    )
    user_router.message.middleware(DatabaseMiddleware())
    admin_router.message.middleware(DatabaseMiddleware())
    admin_router.callback_query.middleware(DatabaseMiddleware())
    dp.include_router(admin_router)
    dp.include_router(user_router)
    await dp.start_polling(bot)



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())