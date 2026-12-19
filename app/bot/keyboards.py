from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardMarkup, InlineKeyboardBuilder

from app.bot.texts import BUTTONS


def create_button(last_message) -> ReplyKeyboardMarkup:
    button_list = BUTTONS.get(last_message, BUTTONS["/start"])
    builder = ReplyKeyboardBuilder()
    for btn in button_list:
        builder.button(text=btn)
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

def create_button_exchange():
    builder = ReplyKeyboardBuilder()
    builder.button(text="✅ Купить")
    builder.button(text="❌ Отмена")
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

def create_button_verification():
    builder = ReplyKeyboardBuilder()
    builder.button(text="✅ Подтвердить")
    builder.button(text="❌ Отмена")
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

def create_users_keyboard(users: list[tuple[int, str]]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for telegram_id, button_text in users:
        builder.button(
            text=button_text,
            callback_data=f"credit_user:{telegram_id}",
        )

    builder.adjust(1)
    return builder.as_markup()
