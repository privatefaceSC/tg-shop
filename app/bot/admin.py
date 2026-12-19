from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery

from app.bot.keyboards import create_button, create_button_verification, create_users_keyboard
from app.bot.texts import (
    ADMIN_ADD_BALANCE_TEXT,
    ADMIN_CREDIT_FAILED_TEXT,
    ADMIN_INVALID_AMOUNT_TEXT,
    ADMIN_ORDERS_TEXT,
    ADMIN_PANEL_TEXT,
    ADMIN_USER_NOT_FOUND_TEXT,
    BUTTONS_TEXT,
    CANCEL_TEXT,
    WELCOME_TEXT,
    admin_credit_confirmation_text,
    admin_credit_success_text,
    admin_enter_amount_text,
)
from app.core.config import get_settings
from app.services.admin import AdminServices
from app.services.user import UserServices

from aiogram import Bot
from aiogram.exceptions import TelegramAPIError


router = Router()

settings = get_settings()
router.message.filter(F.from_user.id == settings.ADMIN_ID)
router.callback_query.filter(F.from_user.id == settings.ADMIN_ID)


class AddBalanceFlow(StatesGroup):
    waiting_user_id = State()
    waiting_amount_points = State()
    waiting_verification = State()


@router.message(Command("admin"))
async def command_admin(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()

    await message.answer(
        ADMIN_PANEL_TEXT,
        reply_markup=create_button(BUTTONS_TEXT["admin_panel"]),
    )


@router.message(F.text == BUTTONS_TEXT["admin_add_balance"])
async def command_admin_add_balance(
    message: Message,
    state: FSMContext,
    user_service: UserServices,
    bot: Bot,
) -> None:
    await state.clear()

    users_for_keyboard = []

    for telegram_id in user_service.get_all_telegram_ids():
        # if telegram_id == settings.ADMIN_ID:
        #     continue

        try:
            chat = await bot.get_chat(telegram_id)
        except TelegramAPIError:
            button_text = f"Участник · {telegram_id}"
        else:
            if chat.username:
                button_text = f"@{chat.username}"
            else:
                full_name = " ".join(
                    part
                    for part in (chat.first_name, chat.last_name)
                    if part
                )
                button_text = f"{full_name or 'Участник'} · {telegram_id}"

        users_for_keyboard.append((telegram_id, button_text))

    if not users_for_keyboard:
        await message.answer("В базе пока нет зарегистрированных участников.")
        return

    await state.set_state(AddBalanceFlow.waiting_user_id)

    await message.answer(
        ADMIN_ADD_BALANCE_TEXT,
        reply_markup=create_users_keyboard(users_for_keyboard),
    )


@router.callback_query(AddBalanceFlow.waiting_user_id,F.data.startswith("credit_user:"),)
async def command_select_user(
    callback: CallbackQuery,
    state: FSMContext,
    user_service: UserServices,
    bot: Bot,
) -> None:
    telegram_id = int(callback.data.split(":", 1)[1])

    balance = user_service.view_balance(telegram_id=telegram_id)
    if balance is None:
        await callback.answer(
            "Участник не найден в базе.",
            show_alert=True,
        )
        return

    await callback.answer()

    try:
        chat = await bot.get_chat(telegram_id)
        username_text = (
            f"@{chat.username}"
            if chat.username
            else "не указан"
        )
    except TelegramAPIError:
        username_text = "не указан или недоступен"

    await state.update_data(
        telegram_id=telegram_id,
        username=username_text,
    )
    await state.set_state(AddBalanceFlow.waiting_amount_points)

    if callback.message is not None:
        await callback.message.edit_reply_markup(reply_markup=None)

    await bot.send_message(
        chat_id=callback.from_user.id,
        text=admin_enter_amount_text(
            telegram_id=telegram_id,
            username=username_text,
            balance=balance,
        ),
        reply_markup=create_button(BUTTONS_TEXT["admin_add_balance"]),
    )
@router.message(AddBalanceFlow.waiting_amount_points,F.text.regexp(r"^-?\d+$"),)
async def command_enter_points(
    message: Message,
    state: FSMContext,
    admin_service: AdminServices,
    user_service: UserServices,
) -> None:
    quantity = int(message.text)

    error = admin_service.check_amount(quantity)
    if error is not None:
        await message.answer(error)
        return
    data = await state.get_data()
    telegram_id = data["telegram_id"]
    username = data["username"]

    balance = user_service.view_balance(telegram_id)
    if balance is None:
        await message.answer(ADMIN_USER_NOT_FOUND_TEXT)
        return



    await state.update_data(quantity=quantity)
    await state.set_state(AddBalanceFlow.waiting_verification)

    await message.answer(
        admin_credit_confirmation_text(
            telegram_id=telegram_id,
            amount=quantity,
            username=username,
            balance=balance,
        ),
        reply_markup=create_button_verification(),
    )


@router.message(AddBalanceFlow.waiting_verification,F.text == BUTTONS_TEXT["verification"])
async def command_enter_verification(
    message: Message,
    state: FSMContext,
    admin_service: AdminServices,
    bot: Bot,
) -> None:
    data = await state.get_data()

    telegram_id = data["telegram_id"]
    quantity = data["quantity"]
    username = data["username"]

    balance = admin_service.add_balance(
        telegram_id=telegram_id,
        amount=quantity,
    )
    await state.clear()

    if balance is None:
        await message.answer(
            ADMIN_CREDIT_FAILED_TEXT,
            reply_markup=create_button(BUTTONS_TEXT["admin_panel"]),
        )
        return
    try:
        await bot.send_message(
            chat_id=telegram_id,
            text=(
                f"❄️ Вам начислено {quantity} снежинок!\n"
                f"💎 Ваш баланс: {balance} ❄️"
            ),
        )
        notification_status = "\n\n📨 Участнику отправлено уведомление."
    except TelegramAPIError:
        notification_status = (
            "\n\n⚠️ Снежинки начислены, но уведомление отправить не удалось. "
            "Возможно, участник заблокировал бота."
        )

    await message.answer(
        admin_credit_success_text(
            telegram_id=telegram_id,
            amount=quantity,
            balance=balance,
            username=username,
        ) + notification_status,
        reply_markup=create_button(BUTTONS_TEXT["admin_panel"]),
    )

@router.callback_query(
    AddBalanceFlow.waiting_user_id,
    F.data.startswith("credit_user:"),
)

@router.message(AddBalanceFlow.waiting_user_id,F.text == BUTTONS_TEXT["cancel"],)
@router.message(AddBalanceFlow.waiting_amount_points,F.text == BUTTONS_TEXT["cancel"],)
@router.message(AddBalanceFlow.waiting_verification,F.text == BUTTONS_TEXT["cancel"],)
async def command_cancel_add_balance(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()

    await message.answer(
        CANCEL_TEXT,
        reply_markup=create_button(BUTTONS_TEXT["admin_panel"]),
    )


@router.message(F.text == BUTTONS_TEXT["admin_orders"])
async def command_admin_orders(message: Message) -> None:
    await message.answer(
        ADMIN_ORDERS_TEXT,
    )


@router.message(F.text == BUTTONS_TEXT["admin_to_menu"])
async def command_admin_to_menu(
    message: Message,
    state: FSMContext,
) -> None:
    await state.clear()

    await message.answer(
        WELCOME_TEXT,
        reply_markup=create_button("/start"),
    )