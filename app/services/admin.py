from enum import Enum, auto

from app.repositories.user import UserRepository


MAX_BALANCE = 2_147_483_647  # Верхняя граница INTEGER для users.balance.


class CreditError(Enum):
    USER_NOT_FOUND = auto()
    INVALID_AMOUNT = auto()
    BALANCE_LIMIT = auto()


def validate_amount(amount: int, balance: int = 0) -> CreditError | None:
    if amount <= 0:
        return CreditError.INVALID_AMOUNT
    if balance + amount > MAX_BALANCE:
        return CreditError.BALANCE_LIMIT
    return None


class AdminService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    def get_all_telegram_ids(self) -> list[int]:
        return self.users.get_all_telegram_ids()

    def get_balance(self, telegram_id: int) -> int | None:
        return self.users.get_balance(telegram_id)

    def prepare_credit(self, telegram_id: int, amount: int) -> int | CreditError:
        """Проверить сумму и вернуть текущий баланс для подтверждения."""
        balance = self.users.get_balance(telegram_id)
        if balance is None:
            return CreditError.USER_NOT_FOUND
        error = validate_amount(amount, balance)
        return error if error is not None else balance

    def credit(self, telegram_id: int, amount: int) -> int | CreditError:
        error = validate_amount(amount)
        if error is not None:
            return error

        # После показа суммы баланс мог измениться. Лимит проверяется в самом UPDATE.
        balance = self.users.add_balance(telegram_id, amount, max_balance=MAX_BALANCE)
        if balance is not None:
            return balance
        if self.users.get_balance(telegram_id) is None:
            return CreditError.USER_NOT_FOUND
        return CreditError.BALANCE_LIMIT
