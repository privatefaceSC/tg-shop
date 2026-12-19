from app.bot.texts import buttons, menu
from app.catalog import MIN_EXCHANGE, SNOWFLAKES_PER_UNIT, Currency
from app.services.user import Exchange, ExchangeError, Order, Purchase


SYMBOLS = {Currency.STARS: "⭐️", Currency.RUBLES: "₽"}

EXCHANGE_ERRORS = {
    ExchangeError.USER_NOT_FOUND: menu.NOT_REGISTERED,
    ExchangeError.BELOW_MINIMUM: f"❌ Минимальная сумма обмена — {MIN_EXCHANGE} ❄️.",
    ExchangeError.INSUFFICIENT_BALANCE: "❌ Недостаточно средств.",
    ExchangeError.INCOMPLETE_UNIT: (
        "❌ Для обмена на звёзды введи чётное количество снежинок.\n"
        "Например, 500, 502 или 504."
    ),
}

PURCHASE_FAILED = "❌ Не удалось выполнить покупку. Проверьте баланс и регистрацию."
EXCHANGE_FAILED = "❌ Не удалось выполнить обмен. Проверьте баланс и регистрацию."
NOTIFICATION_FAILED = (
    "⚠️ Снежинки списаны, но отправить заявку администратору не удалось. "
    "Свяжитесь с ним напрямую."
)


def rate(currency: Currency) -> str:
    return f"{SNOWFLAKES_PER_UNIT[currency]} ❄️ = 1 {SYMBOLS[currency]}"


EXCHANGE_MENU = (
    "💱 ОБМЕН БАЛЛОВ ❄️\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    f"{buttons.STARS}\n{rate(Currency.STARS)}\n\n"
    f"{buttons.RUBLES}\n{rate(Currency.RUBLES)}\n\n"
    "Выбери направление обмена:"
)


def enter_amount(currency: Currency) -> str:
    return (
        "💱 ВВОД СУММЫ\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"Курс: {rate(currency)}\n\n"
        "Введи количество снежинок для обмена:"
    )


def payout(exchange: Exchange) -> str:
    return f"{exchange.amount} {SYMBOLS[exchange.currency]}"


def confirmation(order: Order) -> str:
    if isinstance(order, Purchase):
        return (
            "🛒 ПОДТВЕРЖДЕНИЕ ПОКУПКИ\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            f"🎁 Товар: {order.product}\n"
            f"💰 Цена: {order.price} ❄️\n"
            f"💎 Твой баланс: {order.balance} ❄️\n\n"
            "Подтверждаешь покупку?"
        )
    return (
        "🔄 ПОДТВЕРЖДЕНИЕ ОБМЕНА\n\n"
        f"Вы отдаёте: {order.price} ❄️\n"
        f"Получите: {payout(order)}\n\n"
        "Подтверждаете обмен?"
    )


def payment_failed(order: Order) -> str:
    return PURCHASE_FAILED if isinstance(order, Purchase) else EXCHANGE_FAILED


def order_description(order: Order) -> str:
    if isinstance(order, Purchase):
        return f"покупку {order.product} за {order.price} ❄️"
    return f"обмен {order.price} ❄️ на {payout(order)}"


def admin_notification(order: Order, telegram_id: int, username: str | None) -> str:
    sender = f"@{username} · {telegram_id}" if username else f"ID {telegram_id}"
    return f"👤 {sender}\nЗаявка на {order_description(order)}."


def success(order: Order) -> str:
    return (
        f"Заявка на {order_description(order)} отправлена.\n"
        "Ожидайте сообщения от администратора."
    )
