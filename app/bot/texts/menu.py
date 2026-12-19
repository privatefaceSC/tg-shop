from app.bot.texts import buttons
from app.catalog import GAME_PRODUCTS, PREMIUM_PRODUCTS


WELCOME = (
    "👋 Добро пожаловать в CT-Σ SHOP!\n\n"
    "Здесь участники клуба получают снежинки за достижения "
    "и обменивают их на награды. Выбери раздел ниже."
)

CATALOG = (
    "🏪 CT-Σ SHOP | КАТАЛОГ\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    f"{buttons.GAME_STORE} — игровые товары\n"
    f"{buttons.PREMIUM}\n"
    f"{buttons.EXCHANGE}\n\n"
    "Выбери раздел 👇"
)

CANCELLED = "Отменено"
NOT_REGISTERED = "❌ Сначала отправьте команду /start."


def product_list(title: str, products: dict[str, int]) -> str:
    items = "\n".join(f"🎁 {name} — {price} ❄️" for name, price in products.items())
    return f"{title}\n━━━━━━━━━━━━━━━━━━\n\n{items}\n\nВыбери товар:"


GAME_STORE = product_list(buttons.GAME_STORE.upper(), GAME_PRODUCTS)
PREMIUM = product_list(buttons.PREMIUM.upper(), PREMIUM_PRODUCTS)


def balance(telegram_id: int, username: str | None, amount: int) -> str:
    name = f"@{username}" if username else "не указан"
    return (
        "💰 МОЙ БАЛАНС\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"👤 Username: {name}\n"
        f"🆔 ID: {telegram_id}\n"
        f"💎 Баланс: {amount} ❄️"
    )
