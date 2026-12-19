from aiogram import Bot
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from app.bot import keyboards
from app.bot.telegram import get_member, notify, remove_inline_keyboard
from app.bot.texts import admin as texts
from app.bot.texts import menu
from app.services.admin import AdminService, CreditError


class AddBalanceFlow(StatesGroup):
    waiting_user_id = State()
    waiting_amount_points = State()
    waiting_verification = State()


async def start(
    message: Message, state: FSMContext, admin_service: AdminService, bot: Bot
) -> None:
    await state.clear()
    members = {}
    for telegram_id in admin_service.get_all_telegram_ids():
        members[telegram_id] = await get_member(bot, telegram_id)

    if not members:
        await message.answer(texts.NO_MEMBERS, reply_markup=keyboards.ADMIN_PANEL)
        return

    selection = await message.answer(
        texts.SELECT_MEMBER,
        reply_markup=keyboards.members(members.values()),
    )
    await state.set_data({"members": members, "selection_id": selection.message_id})
    await state.set_state(AddBalanceFlow.waiting_user_id)


async def select_member(
    callback: CallbackQuery,
    callback_data: keyboards.CreditUser,
    state: FSMContext,
    admin_service: AdminService,
    bot: Bot,
) -> None:
    data = await state.get_data()
    message = callback.message
    member = data["members"].get(callback_data.telegram_id)
    if (
        not isinstance(message, Message)
        or message.message_id != data["selection_id"]
        or member is None
    ):
        await expired_selection(callback)
        return

    balance = admin_service.get_balance(member.telegram_id)
    if balance is None:
        await callback.answer(texts.MEMBER_NOT_FOUND, show_alert=True)
        return

    await callback.answer()
    await state.set_data({"member": member})
    await state.set_state(AddBalanceFlow.waiting_amount_points)
    await remove_inline_keyboard(message)
    await bot.send_message(
        chat_id=callback.from_user.id,
        text=texts.enter_amount(member, balance),
        reply_markup=keyboards.CANCEL,
    )


async def expired_selection(callback: CallbackQuery) -> None:
    await callback.answer(texts.EXPIRED_SELECTION, show_alert=True)


async def enter_amount(message: Message, state: FSMContext, admin_service: AdminService) -> None:
    data = await state.get_data()
    member = data["member"]
    amount = int(message.text)
    balance = admin_service.prepare_credit(member.telegram_id, amount)
    if balance is CreditError.USER_NOT_FOUND:
        await state.clear()
        await message.answer(texts.CREDIT_ERRORS[balance], reply_markup=keyboards.ADMIN_PANEL)
        return
    if isinstance(balance, CreditError):
        await message.answer(texts.CREDIT_ERRORS[balance])
        return

    await state.update_data(amount=amount)
    await state.set_state(AddBalanceFlow.waiting_verification)
    await message.answer(
        texts.confirmation(member, balance, amount),
        reply_markup=keyboards.CONFIRM_CREDIT,
    )


async def confirm(
    message: Message, state: FSMContext, admin_service: AdminService, bot: Bot
) -> None:
    data = await state.get_data()
    member = data["member"]
    amount = data["amount"]
    balance = admin_service.credit(member.telegram_id, amount)
    await state.clear()

    if isinstance(balance, CreditError):
        await message.answer(texts.CREDIT_ERRORS[balance], reply_markup=keyboards.ADMIN_PANEL)
        return

    notified = await notify(bot, member.telegram_id, texts.notification(amount, balance))
    await message.answer(
        texts.success(member, amount, balance, notified),
        reply_markup=keyboards.ADMIN_PANEL,
    )


async def cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(menu.CANCELLED, reply_markup=keyboards.ADMIN_PANEL)
