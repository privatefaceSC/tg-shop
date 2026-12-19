from collections.abc import Iterable

from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardMarkup, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

from app.bot.telegram import Member
from app.bot.texts import admin, buttons
from app.catalog import GAME_PRODUCTS, PREMIUM_PRODUCTS


def reply(*labels: str) -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    for label in labels:
        builder.button(text=label)
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


MAIN_MENU = reply(buttons.CATALOG, buttons.BALANCE)
BALANCE = reply(buttons.CATALOG, buttons.BACK)
CATALOG = reply(buttons.GAME_STORE, buttons.PREMIUM, buttons.EXCHANGE, buttons.BACK)
GAME_STORE = reply(*GAME_PRODUCTS, buttons.TO_CATALOG)
PREMIUM = reply(*PREMIUM_PRODUCTS, buttons.TO_CATALOG)
EXCHANGE = reply(*buttons.CURRENCIES, buttons.TO_CATALOG)
CHECKOUT = reply(buttons.BUY, buttons.CANCEL)
CANCEL = reply(buttons.CANCEL)

ADMIN_PANEL = reply(buttons.CREDIT, buttons.ORDERS, buttons.TO_MENU)
CONFIRM_CREDIT = reply(buttons.CONFIRM, buttons.CANCEL)


class CreditUser(CallbackData, prefix="credit_user"):
    telegram_id: int


def members(users: Iterable[Member]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for user in users:
        builder.button(
            text=admin.member_button(user),
            callback_data=CreditUser(telegram_id=user.telegram_id),
        )
    builder.adjust(1)
    return builder.as_markup()
