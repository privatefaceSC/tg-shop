from dataclasses import dataclass

from aiogram import Bot
from aiogram.exceptions import TelegramAPIError
from aiogram.types import Message


@dataclass(frozen=True)
class Member:
    telegram_id: int
    username: str | None = None
    full_name: str = ""


async def get_member(bot: Bot, telegram_id: int) -> Member:
    try:
        chat = await bot.get_chat(telegram_id)
    except TelegramAPIError:
        return Member(telegram_id)

    full_name = " ".join(part for part in (chat.first_name, chat.last_name) if part)
    return Member(telegram_id, chat.username, full_name)


async def notify(bot: Bot, chat_id: int, text: str) -> bool:
    try:
        await bot.send_message(chat_id=chat_id, text=text)
    except TelegramAPIError:
        return False
    return True


async def remove_inline_keyboard(message: Message) -> None:
    try:
        await message.edit_reply_markup(reply_markup=None)
    except TelegramAPIError:
        # Переход к вводу суммы не зависит от возможности изменить старое сообщение.
        pass
