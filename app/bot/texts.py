GOODS = {
    "Улучшение в Brawl Pass +" : 500,
    "Brawl Pass": 700,
    "Brawl Pass +": 1200,
    "Pass +": 2500,
    "Маленький ящик": 300,
    "Стандартный ящик": 600,
    "Мега ящик": 3000,
    "Telegram Premium 1 месяц": 700,
    "Telegram Premium 3 месяца": 1000,
    "Telegram Premium 6 месяцев": 1400,
    "Telegram Premium 12 месяцев": 2500,
}

USER_NOT_FOUND_TEXT = "❌ Сначала отправьте команду /start."

BUTTONS_TEXT = {
    "start": "/start",
    "catalog" : "🏪 Каталог",
    "balance": "💰 Мой баланс",
    "main_store": "🎮 Основной магазин",
    "telegram_premium": "💎 Telegram Premium",
    "exchange_points": "🔄 Обмен баллов",
    "on_catalog" : "⬅️ В каталог",
    "back" : "⬅️ Назад",
    "star_exchange": "⭐️ Telegram Stars",
    "rubles_exchange": "₽ Рубли",
    "buy": "✅ Купить",
    "cancel": "❌ Отмена",
    "admin_panel": "/admin",
    "admin_add_balance": "❄️ Начислить снежинки",
    "admin_orders": "📋 Заявки",
    "admin_to_menu": "⬅️ В главное меню",
    "verification": "✅ Подтвердить"
}
WELCOME_TEXT = (
    "👋 Добро пожаловать в CT-Σ SHOP!\n\n"
    "Здесь участники клуба получают снежинки за достижения "
    "и обменивают их на награды. Выбери раздел ниже."
)

ADMIN_PANEL_TEXT = (
    "👑 ПАНЕЛЬ АДМИНИСТРАТОРА\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "Здесь можно начислить снежинки участникам "
    "и посмотреть заявки.\n\n"
    "Выберите действие 👇"
)

ADMIN_ADD_BALANCE_TEXT = (
    "Выберите участника для начисления:"
)

ADMIN_ORDERS_TEXT = (
    "📋 ЗАЯВКИ\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "Здесь будут отображаться заявки участников."
)

CATALOG_TEXT = (
                "🏪 CT-Σ SHOP | КАТАЛОГ\n"
                "━━━━━━━━━━━━━━━━━━\n\n"
                "🎮 Основной магазин — игровые товары\n"
                "💎 Telegram Premium\n"
                "🔄 Обмен баллов\n\n"
                "Выбери раздел 👇")


def text_balance(user_name: str | None, user_id: int, balance: int):
    BALANCE_TEXT = (
        "💰 МОЙ БАЛАНС\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"👤 Username: @{user_name}\n"
        f"🆔 ID:{user_id}\n"
        f"💎 Баланс: {balance}❄️"
    )
    return BALANCE_TEXT

EXCHANGE_STAR_TEXT = ("💱 ВВОД СУММЫ\n"
                    "━━━━━━━━━━━━━━━━━━\n\n"
                    "Курс: 1 ❄️ = 0.5⭐️\n\n"
                    "Введи количество баллов ❄️ для обмена:")
EXCHANGE_RUBLES_TEXT = ("💱 ВВОД СУММЫ\n"
                    "━━━━━━━━━━━━━━━━━━\n\n"
                    "Курс: 1 ❄️ = 1₽\n\n"
                    "Введи количество баллов ❄️ для обмена:")

def pay_text(price_name, price, balance):
    return (
        "🛒 ПОДТВЕРЖДЕНИЕ ПОКУПКИ\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"🎁 Товар: {price_name}\n"
        f"💰 Цена: {price} ❄️\n"
        f"💎 Твой баланс: {balance} ❄️\n\n"
        "Подтверждаешь покупку?"
    )


BUTTONS = {
    "/start": ["🏪 Каталог", "💰 Мой баланс"],
    "🏪 Каталог": ["🎮 Основной магазин", "💎 Telegram Premium", "🔄 Обмен баллов", "⬅️ Назад"],
    "💰 Мой баланс": ["🏪 Каталог", "⬅️ Назад"],
    "🎮 Основной магазин": ["Улучшение в Brawl Pass +", "Brawl Pass", "Brawl Pass +", "Pass +", "Маленький ящик", "Стандартный ящик", "Мега ящик", "⬅️ В каталог", ],
    "💎 Telegram Premium": [
        "Telegram Premium 1 месяц",
        "Telegram Premium 3 месяца",
        "Telegram Premium 6 месяцев",
        "Telegram Premium 12 месяцев",
        "⬅️ В каталог"
    ],

    "🔄 Обмен баллов": ["⭐️ Telegram Stars", "₽ Рубли", "⬅️ В каталог"],

    "Улучшение в Brawl Pass +": ["✅ Купить", "❌ Отмена"],
    "Brawl Pass": ["✅ Купить", "❌ Отмена"],
    "Brawl Pass +": ["✅ Купить", "❌ Отмена"],
    "Pass +": ["✅ Купить", "❌ Отмена"],
    "Telegram Premium 1 месяц": ["✅ Купить", "❌ Отмена"],
    "Telegram Premium 3 месяца": ["✅ Купить", "❌ Отмена"],
    "Telegram Premium 6 месяцев": ["✅ Купить", "❌ Отмена"],
    "Telegram Premium 12 месяцев": ["✅ Купить", "❌ Отмена"],
    "Маленький ящик": ["✅ Купить", "❌ Отмена"],
    "Стандартный ящик": ["✅ Купить", "❌ Отмена"],
    "Мега ящик": ["✅ Купить", "❌ Отмена"],



    "⭐️ Telegram Stars": ["❌ Отмена"],
    "₽ Рубли": ["❌ Отмена"],

    "⬅️ Назад": ["🏪 Каталог", "💰 Мой баланс"],
    "⬅️ В каталог": ["🎮 Основной магазин", "💎 Telegram Premium", "🔄 Обмен баллов", "⬅️ Назад"],

    # Кнопка "Отмена" возвращает в предыдущий раздел (упрощённо — в каталог)
    "❌ Отмена": ["🏪 Каталог", "💰 Мой баланс"],
    "✅ Купить": ["🎮 Основной магазин", "💎 Telegram Premium", "🔄 Обмен баллов", "⬅️ Назад"],
    "❌ Недостаточно средств": ["❌ Отмена"],
    "/admin": [
        "❄️ Начислить снежинки",
        "📋 Заявки",
        "⬅️ В главное меню",
    ],
    "❄️ Начислить снежинки": ["❌ Отмена"],



}


MAIN_STORE_TEXT = (
    "🎮 ОСНОВНОЙ МАГАЗИН\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    f"🎁 Улучшение в Brawl Pass + — {GOODS["Улучшение в Brawl Pass +"]}\n"
    f"🎁 Brawl Pass — {GOODS["Brawl Pass"]}\n"
    f"🎁 Brawl Pass + — {GOODS["Brawl Pass +"]}\n"
    f"🎁 Pass + — {GOODS["Pass +"]}\n\n"
    f"🎁 Маленький ящик — {GOODS["Маленький ящик"]}\n"
    f"🎁 Стандартный ящик — {GOODS["Стандартный ящик"]}\n"
    f"🎁 Мега ящик — {GOODS["Мега ящик"]}\n\n"
    "Выбери товар:"

)

TELEGRAM_PREMIUM_TEXT = (
    "💎 TELEGRAM PREMIUM\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    f"🎁Telegram Premium 1 месяц — {GOODS["Telegram Premium 1 месяц"]}\n"
    f"🎁Telegram Premium 3 месяца — {GOODS["Telegram Premium 3 месяца"]}\n"
    f"🎁Telegram Premium 6 месяцев — {GOODS["Telegram Premium 6 месяцев"]}\n"
    f"🎁Telegram Premium 12 месяцев — {GOODS["Telegram Premium 12 месяцев"]}\n\n"
    "Выбери товар:"
)

CANCEL_TEXT = "Отменено"

EXCHANGE_POINTS = (
    "💱 ОБМЕН БАЛЛОВ ❄️\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "⭐️ Telegram Stars\n"
    "1❄️ = 0,5⭐️\n\n"
    "₽ Рубли\n"
    "1❄️ = 1₽\n\n"
    "Выбери направление обмена:"
)



TEXT_BUTTONS = {
    BUTTONS_TEXT["start"]: WELCOME_TEXT,
    BUTTONS_TEXT["catalog"]: CATALOG_TEXT,
    BUTTONS_TEXT["main_store"]: MAIN_STORE_TEXT,
    BUTTONS_TEXT["telegram_premium"]: TELEGRAM_PREMIUM_TEXT,
    BUTTONS_TEXT["exchange_points"]: EXCHANGE_POINTS,
    BUTTONS_TEXT["on_catalog"]: CATALOG_TEXT,
    BUTTONS_TEXT["back"]: WELCOME_TEXT,
    BUTTONS_TEXT["star_exchange"]: EXCHANGE_STAR_TEXT,
    BUTTONS_TEXT["rubles_exchange"]: EXCHANGE_RUBLES_TEXT,
    BUTTONS_TEXT["cancel"]: CANCEL_TEXT,
    BUTTONS_TEXT["admin_panel"]: ADMIN_PANEL_TEXT,
    BUTTONS_TEXT["admin_add_balance"]: ADMIN_ADD_BALANCE_TEXT,
    BUTTONS_TEXT["admin_orders"]: ADMIN_ORDERS_TEXT,
    BUTTONS_TEXT["admin_to_menu"]: ADMIN_PANEL_TEXT

}

PURCHASE_FAILED_TEXT = (
    "❌ Не удалось выполнить покупку: пользователь не найден "
    "или недостаточно снежинок."
)

EXCHANGE_FAILED_TEXT = (
    "❌ Не удалось выполнить обмен: пользователь не найден "
    "или недостаточно снежинок."
)


def purchase_success_text(product: str, price: int) -> str:
    return (
        f"Заявка на покупку: {product} за {price} ❄️ отправлена.\n"
        "Ожидайте сообщения от администратора."
    )


def exchange_success_text(
    price: int,
    currency: int,
    currency_symbol: str,
) -> str:
    return (
        f"Заявка на обмен {price} ❄️ на {currency} {currency_symbol} "
        "отправлена.\n"
        "Ожидайте сообщения от администратора."
    )


def exchange_confirmation_text(
    quantity: int,
    currency: int,
    currency_symbol: str,
) -> str:
    return (
        "🔄 ПОДТВЕРЖДЕНИЕ ОБМЕНА\n\n"
        f"Вы отдаёте: {quantity} ❄️\n"
        f"Получите: {currency} {currency_symbol}\n\n"
        "Подтверждаете обмен?"
    )

ADMIN_USER_NOT_FOUND_TEXT = (
    "❌ Пользователь с таким Telegram ID не найден.\n"
    "Проверьте ID и попробуйте ещё раз."
)

ADMIN_INVALID_AMOUNT_TEXT = (
    "❌ Количество снежинок должно быть больше нуля."
)

ADMIN_CREDIT_FAILED_TEXT = (
    "❌ Не удалось начислить снежинки: пользователь не найден."
)


def admin_enter_amount_text(telegram_id: int, username: str | None, balance: int) -> str:
    return (
        "Введите количество снежинок, которое хотите начислить "
        "участнику:\n\n"
        f"🆔 Telegram ID: {telegram_id}\n"
        f"👤 Username: {username}\n"
        f"💎 Текущий баланс: {balance} ❄️"
    )


def admin_credit_confirmation_text(telegram_id: int, username: str | None, balance: int, amount: int) -> str:
    return (
        "❄️ ПОДТВЕРЖДЕНИЕ НАЧИСЛЕНИЯ\n\n"
        f"🆔 Telegram ID: {telegram_id}\n"
        f"👤 Username: {username}\n"
        f"💎 Баланс: {balance} ❄️\n\n"
        f"Количество: {amount} ❄️\n\n"
        "Всё верно?"
    )


def admin_credit_success_text(
    telegram_id: int,
    amount: int,
    balance: int,
    username: str | None
) -> str:
    return (
        "✅ Снежинки начислены\n\n"
        f"🆔 Telegram ID: {telegram_id}\n"
        f"👤 Username: {username}\n\n"
        f"Начислено: {amount} ❄️\n"
        f"💎 Новый баланс: {balance} ❄️"
    )




