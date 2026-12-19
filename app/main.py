import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import SimpleEventIsolation

from app.bot import admin, user
from app.core.config import get_settings
from app.db.sessions import init_database
from app.repositories.user import UserRepository
from app.services.admin import AdminService
from app.services.user import UserService


def create_dispatcher(admin_id: int, users: UserRepository) -> Dispatcher:
    dispatcher = Dispatcher(
        events_isolation=SimpleEventIsolation(),
        user_service=UserService(users),
        admin_service=AdminService(users),
        admin_id=admin_id,
    )
    dispatcher.include_router(admin.create_router(admin_id))
    dispatcher.include_router(user.create_router())
    return dispatcher


async def main() -> None:
    settings = get_settings()
    sessions = init_database(settings.DATABASE_URL)
    dispatcher = create_dispatcher(settings.ADMIN_ID, UserRepository(sessions))
    await dispatcher.start_polling(Bot(token=settings.TOKEN))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
