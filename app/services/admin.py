from sqlalchemy.orm import Session

from app.repositories.admin import AdminRepository


class AdminServices:
    def __init__(self, db: Session):
        self.admin_repository = AdminRepository(db)

    def check_amount(self, amount: int) -> str | None:
        if amount <= 0 and amount < 2147483647:
            return "❌ Количество снежинок должно быть больше нуля."

        return None

    def add_balance(self, telegram_id: int, amount: int) -> int | None:
        new_balance = self.admin_repository.add_balance(
            telegram_id=telegram_id,
            amount=amount,
        )

        if new_balance is None:
            return None

        self.admin_repository.commit()
        return new_balance

    def get_all_telegram_ids(self) -> list[int]:
        return self.user_repository.get_all_telegram_ids()