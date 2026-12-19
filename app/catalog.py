from enum import StrEnum


GAME_PRODUCTS = {
    "Улучшение в Brawl Pass +": 500,
    "Brawl Pass": 700,
    "Brawl Pass +": 1200,
    "Pass +": 2500,
    "Маленький ящик": 300,
    "Стандартный ящик": 600,
    "Мега ящик": 3000,
}

PREMIUM_PRODUCTS = {
    "Telegram Premium 1 месяц": 700,
    "Telegram Premium 3 месяца": 1000,
    "Telegram Premium 6 месяцев": 1400,
    "Telegram Premium 12 месяцев": 2500,
}

PRICES = GAME_PRODUCTS | PREMIUM_PRODUCTS


class Currency(StrEnum):
    STARS = "stars"
    RUBLES = "rubles"


MIN_EXCHANGE = 500
SNOWFLAKES_PER_UNIT = {
    Currency.STARS: 2,
    Currency.RUBLES: 1,
}
