from pathlib import Path

from aiogram import F, Router, Bot
from aiogram.exceptions import TelegramAPIError
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import FSInputFile, Message

from app.bot.keyboards import create_button, create_button_exchange
from app.bot.texts import (
    BUTTONS_TEXT,
    CANCEL_TEXT,
    CATALOG_TEXT,
    EXCHANGE_POINTS,
    EXCHANGE_RUBLES_TEXT,
    EXCHANGE_STAR_TEXT,
    GOODS,
    MAIN_STORE_TEXT,
    TELEGRAM_PREMIUM_TEXT,
    USER_NOT_FOUND_TEXT,
    WELCOME_TEXT,
    pay_text,
    text_balance,
    EXCHANGE_FAILED_TEXT,
    PURCHASE_FAILED_TEXT,
    exchange_confirmation_text,
    exchange_success_text,
    purchase_success_text,
)
from app.core.config import get_settings
from app.services.user import UserServices

settings = get_settings()

admin_id = settings.ADMIN_ID

router = Router()




class BuyFlow(StatesGroup):
    waiting_quantity = State()
    waiting_confirm = State()


@router.message(CommandStart())
async def command_start(
    message: Message,
    state: FSMContext,
    user_service: UserServices,
) -> None:
    user_service.register_user(message.from_user.id)

    await state.clear()
    await message.answer(
        WELCOME_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["catalog"])
async def command_catalog(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()

    photo_path = (
        Path(__file__).resolve().parents[1]
        / "images"
        / "photo_2026-12-11_15-50-08.jpg"
    )

    await message.answer_photo(
        photo=FSInputFile(photo_path),
        caption=CATALOG_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["main_store"])
async def command_category_game_rewards(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer(
        MAIN_STORE_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["telegram_premium"])
async def command_category_telegram_premium(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer(
        TELEGRAM_PREMIUM_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["exchange_points"])
async def command_category_exchange(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer(
        EXCHANGE_POINTS,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["balance"])
async def command_balance(
    message: Message,
    state: FSMContext,
    user_service: UserServices,
) -> None:
    user_name = message.from_user.username
    user_id = message.from_user.id

    balance = user_service.view_balance(telegram_id=user_id)

    if balance is None:
        await message.answer(USER_NOT_FOUND_TEXT)
        return

    await state.clear()
    await message.answer(
        text_balance(
            user_name=user_name,
            user_id=user_id,
            balance=balance,
        ),
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["on_catalog"])
async def command_back_to_catalog(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer(
        CATALOG_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["back"])
async def command_back_to_main(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer(
        WELCOME_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text.in_(GOODS))
async def command_select_item(
    message: Message,
    state: FSMContext,
    user_service: UserServices,
) -> None:
    price_name = message.text
    price = GOODS[message.text]

    await state.update_data(
        product=price_name,
        price=price,
        kind="product",
    )
    await state.set_state(BuyFlow.waiting_confirm)

    balance = user_service.view_balance(message.from_user.id)
    text = pay_text(price_name, price, balance)

    await message.answer(
        text,
        reply_markup=create_button(message.text),
    )


@router.message(BuyFlow.waiting_confirm, F.text == BUTTONS_TEXT["buy"])
async def command_confirm_buy(
    message: Message,
    state: FSMContext,
    user_service: UserServices,
    bot: Bot,
) -> None:
    data = await state.get_data()

    product = data["product"]
    price = data["price"]

    paid = user_service.pay(
        telegram_id=message.from_user.id,
        price=price,
    )

    if data["kind"] == "product":
        if not paid:
            await message.answer(
                PURCHASE_FAILED_TEXT,
                reply_markup=create_button(message.text),
            )
            await state.clear()
            return

        await state.clear()

        try:
            await bot.send_message(
                chat_id=admin_id,
                text=(
                    f"Пользователь {message.from_user.username}\n"
                    f"отправил запрос на покупку {product} за {price}❄️"
                ),
            )
            notification_status = f"\n\n{purchase_success_text(product=product, price=price)}"
        except TelegramAPIError:
            notification_status = (
                "\n\n⚠️ Уведомление отправить не удалось. "
                "Возможно, админ заблокировал бота."
            )

        await message.answer(
            notification_status,
            reply_markup=create_button(message.text),
        )
        return

    currency = data["currency"]

    if not paid:
        await state.clear()
        await message.answer(
            EXCHANGE_FAILED_TEXT,
            reply_markup=create_button(message.text),
        )
        return

    if product == "⭐️ Telegram Stars":
        currency_symbol = "⭐️"
    else:
        currency_symbol = "₽"

    await state.clear()

    try:
        await bot.send_message(
            chat_id=admin_id,
            text=(
                f"Пользователь {message.from_user.username}\n"
                f"отправил запрос на обмен {price}❄️ на {currency}{currency_symbol}"
        ),
    )
        notification_status = f"\n\n{exchange_success_text(price=price,currency=currency,currency_symbol=currency_symbol,)}"
    except TelegramAPIError:
        notification_status = (
            "\n\n⚠️ Уведомление отправить не удалось. "
            "Возможно, админ заблокировал бота."
        )

    await message.answer(
        notification_status,
        reply_markup=create_button(message.text),
    )


@router.message(BuyFlow.waiting_quantity, F.text == BUTTONS_TEXT["cancel"])
@router.message(BuyFlow.waiting_confirm, F.text == BUTTONS_TEXT["cancel"])
async def command_cancel_buy(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()
    await message.answer(
        CANCEL_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["star_exchange"])
async def command_exchange_star(
    message: Message,
    state: FSMContext,
) -> None:
    await state.update_data(product=message.text)
    await state.set_state(BuyFlow.waiting_quantity)

    await message.answer(
        EXCHANGE_STAR_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(F.text == BUTTONS_TEXT["rubles_exchange"])
async def command_exchange_rubles(
    message: Message,
    state: FSMContext,
) -> None:
    await state.update_data(product=message.text)
    await state.set_state(BuyFlow.waiting_quantity)

    await message.answer(
        EXCHANGE_RUBLES_TEXT,
        reply_markup=create_button(message.text),
    )


@router.message(BuyFlow.waiting_quantity, F.text.regexp(r"^\d+$"))
async def command_enter_quantity(
    message: Message,
    state: FSMContext,
    user_service: UserServices,
) -> None:
    quantity = int(message.text)

    data = await state.get_data()
    product = data["product"]

    examination = user_service.examination_exchange(
        telegram_id=message.from_user.id,
        exchange_price=quantity,
        name_product=product,
    )

    if examination is not None:
        await message.answer(examination)
        return

    currency = user_service.conversion(
        exchange_price=quantity,
        name_product=product,
    )

    await state.update_data(
        product=product,
        price=quantity,
        kind="exchange",
        currency=currency,
    )
    await state.set_state(BuyFlow.waiting_confirm)

    if product == "⭐️ Telegram Stars":
        currency_symbol = "⭐️"
    else:
        currency_symbol = "₽"

    await message.answer(
        exchange_confirmation_text(
            quantity=quantity,
            currency=currency,
            currency_symbol=currency_symbol,
        ),
        reply_markup=create_button_exchange(),
    )

