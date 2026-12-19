from aiogram import BaseMiddleware

from app.db.sessions import Sessionlocal
from app.services.admin import AdminServices
from app.services.user import UserServices


class DatabaseMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        with Sessionlocal() as db:
            data["user_service"] = UserServices(db)
            data["admin_service"] = AdminServices(db)
            return await handler(event, data)

