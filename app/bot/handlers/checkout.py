from aiogram import Bot
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from app.bot import keyboards
from app.bot.telegram import notify
from app.bot.texts import buttons, menu
from app.bot.texts import checkout as texts
from app.services.user import ExchangeError, Order, UserService


class BuyFlow(StatesGroup):
    waiting_quantity = State()
    waiting_confirm = State()


async def select_product(message: Message, state: FSMContext, user_service: UserService) -> None:
    order = user_service.prepare_purchase(message.from_user.id, message.text)
    if order is None:
        await state.clear()
        await message.answer(menu.NOT_REGISTERED)
        return
    await show_confirmation(message, state, order)


async def select_currency(message: Message, state: FSMContext) -> None:
    currency = buttons.CURRENCIES[message.text]
    await state.set_data({"currency": currency})
    await state.set_state(BuyFlow.waiting_quantity)
    await message.answer(texts.enter_amount(currency), reply_markup=keyboards.CANCEL)


async def enter_quantity(message: Message, state: FSMContext, user_service: UserService) -> None:
    data = await state.get_data()
    order = user_service.prepare_exchange(
        telegram_id=message.from_user.id,
        currency=data["currency"],
        price=int(message.text),
    )
    if isinstance(order, ExchangeError):
        await message.answer(texts.EXCHANGE_ERRORS[order])
        return
    await show_confirmation(message, state, order)


async def show_confirmation(message: Message, state: FSMContext, order: Order) -> None:
    await state.set_data({"order": order})
    await state.set_state(BuyFlow.waiting_confirm)
    await message.answer(texts.confirmation(order), reply_markup=keyboards.CHECKOUT)


async def confirm(
    message: Message,
    state: FSMContext,
    user_service: UserService,
    bot: Bot,
    admin_id: int,
) -> None:
    data = await state.get_data()
    order = data["order"]
    user = message.from_user
    paid = user_service.pay(user.id, order)
    await state.clear()

    if not paid:
        await message.answer(texts.payment_failed(order), reply_markup=keyboards.CATALOG)
        return

    notified = await notify(bot, admin_id, texts.admin_notification(order, user.id, user.username))
    result = texts.success(order) if notified else texts.NOTIFICATION_FAILED
    await message.answer(result, reply_markup=keyboards.CATALOG)


async def cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(menu.CANCELLED, reply_markup=keyboards.MAIN_MENU)
