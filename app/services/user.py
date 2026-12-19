from dataclasses import dataclass
from enum import Enum, auto

from app.catalog import MIN_EXCHANGE, PRICES, SNOWFLAKES_PER_UNIT, Currency
from app.repositories.user import UserRepository


@dataclass(frozen=True)
class Purchase:
    product: str
    price: int
    balance: int


@dataclass(frozen=True)
class Exchange:
    currency: Currency
    price: int
    amount: int


type Order = Purchase | Exchange


class ExchangeError(Enum):
    USER_NOT_FOUND = auto()
    BELOW_MINIMUM = auto()
    INSUFFICIENT_BALANCE = auto()
    INCOMPLETE_UNIT = auto()


class UserService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    def register(self, telegram_id: int) -> None:
        self.users.register(telegram_id)

    def get_balance(self, telegram_id: int) -> int | None:
        return self.users.get_balance(telegram_id)

    def prepare_purchase(self, telegram_id: int, product: str) -> Purchase | None:
        balance = self.users.get_balance(telegram_id)
        if balance is None:
            return None
        return Purchase(product=product, price=PRICES[product], balance=balance)

    def prepare_exchange(
        self, telegram_id: int, currency: Currency, price: int
    ) -> Exchange | ExchangeError:
        balance = self.users.get_balance(telegram_id)
        if balance is None:
            return ExchangeError.USER_NOT_FOUND
        if price < MIN_EXCHANGE:
            return ExchangeError.BELOW_MINIMUM
        if price > balance:
            return ExchangeError.INSUFFICIENT_BALANCE

        amount, remainder = divmod(price, SNOWFLAKES_PER_UNIT[currency])
        if remainder:
            return ExchangeError.INCOMPLETE_UNIT
        return Exchange(currency=currency, price=price, amount=amount)

    def pay(self, telegram_id: int, order: Order) -> bool:
        if order.price <= 0:
            return False
        return self.users.reduce_balance(telegram_id, order.price)
