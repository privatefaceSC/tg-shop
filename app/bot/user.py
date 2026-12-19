from aiogram import F, Router
from aiogram.filters import CommandStart, StateFilter

from app.bot.handlers import checkout, menu
from app.bot.handlers.checkout import BuyFlow
from app.bot.texts import buttons
from app.catalog import PRICES


def create_router() -> Router:
    router = Router(name="user")
    router.message.register(menu.start, CommandStart())
    router.message.register(menu.main_menu, F.text == buttons.BACK)
    router.message.register(menu.catalog, F.text == buttons.CATALOG)
    router.message.register(menu.section, F.text.in_(menu.SECTIONS))
    router.message.register(menu.balance, F.text == buttons.BALANCE)

    router.message.register(checkout.select_product, F.text.in_(PRICES))
    router.message.register(checkout.select_currency, F.text.in_(buttons.CURRENCIES))
    router.message.register(checkout.cancel, StateFilter(BuyFlow), F.text == buttons.CANCEL)
    router.message.register(checkout.enter_quantity, BuyFlow.waiting_quantity, F.text.regexp(r"^\d+$"))
    router.message.register(checkout.confirm, BuyFlow.waiting_confirm, F.text == buttons.BUY)
    return router
