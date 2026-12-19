from pathlib import Path

from aiogram.fsm.context import FSMContext
from aiogram.types import FSInputFile, Message

from app.bot import keyboards
from app.bot.texts import admin, buttons, checkout
from app.bot.texts import menu as texts
from app.services.user import UserService


CATALOG_PHOTO = Path(__file__).resolve().parents[2] / "images" / "photo_2026-12-11_15-50-08.jpg"

SECTIONS = {
    buttons.TO_CATALOG: (texts.CATALOG, keyboards.CATALOG),
    buttons.GAME_STORE: (texts.GAME_STORE, keyboards.GAME_STORE),
    buttons.PREMIUM: (texts.PREMIUM, keyboards.PREMIUM),
    buttons.EXCHANGE: (checkout.EXCHANGE_MENU, keyboards.EXCHANGE),
}


async def start(message: Message, state: FSMContext, user_service: UserService) -> None:
    user_service.register(message.from_user.id)
    await main_menu(message, state)


async def main_menu(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(texts.WELCOME, reply_markup=keyboards.MAIN_MENU)


async def catalog(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer_photo(
        photo=FSInputFile(CATALOG_PHOTO),
        caption=texts.CATALOG,
        reply_markup=keyboards.CATALOG,
    )


async def section(message: Message, state: FSMContext) -> None:
    await state.clear()
    text, keyboard = SECTIONS[message.text]
    await message.answer(text, reply_markup=keyboard)


async def balance(message: Message, state: FSMContext, user_service: UserService) -> None:
    await state.clear()
    user = message.from_user
    amount = user_service.get_balance(user.id)
    if amount is None:
        await message.answer(texts.NOT_REGISTERED)
        return
    await message.answer(
        texts.balance(user.id, user.username, amount),
        reply_markup=keyboards.BALANCE,
    )


async def admin_panel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(admin.PANEL, reply_markup=keyboards.ADMIN_PANEL)


async def orders(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(admin.ORDERS, reply_markup=keyboards.ADMIN_PANEL)
