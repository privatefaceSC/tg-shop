from aiogram import F, Router
from aiogram.filters import Command, StateFilter

from app.bot.handlers import credit, menu
from app.bot.handlers.credit import AddBalanceFlow
from app.bot.keyboards import CreditUser
from app.bot.texts import buttons


def create_router(admin_id: int) -> Router:
    router = Router(name="admin")
    router.message.filter(F.from_user.id == admin_id)
    router.callback_query.filter(F.from_user.id == admin_id)

    router.message.register(menu.admin_panel, Command("admin"))
    router.message.register(menu.orders, F.text == buttons.ORDERS)
    router.message.register(menu.main_menu, F.text == buttons.TO_MENU)

    router.message.register(credit.start, F.text == buttons.CREDIT)
    router.message.register(credit.cancel, StateFilter(AddBalanceFlow), F.text == buttons.CANCEL)
    router.callback_query.register(
        credit.select_member, AddBalanceFlow.waiting_user_id, CreditUser.filter()
    )
    router.callback_query.register(credit.expired_selection, CreditUser.filter())
    router.message.register(
        credit.enter_amount, AddBalanceFlow.waiting_amount_points, F.text.regexp(r"^-?\d+$")
    )
    router.message.register(
        credit.confirm, AddBalanceFlow.waiting_verification, F.text == buttons.CONFIRM
    )
    return router
