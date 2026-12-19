from sqlalchemy import update, select
from sqlalchemy.orm import Session

from app.models.user import UserORM


class AdminRepository:
    def __init__(self, db: Session):
        self.db = db

    def add_balance(self, telegram_id: int, amount: int) -> int | None:
        query = (
            update(UserORM)
            .where(UserORM.telegram_id == telegram_id)
            .values(balance=UserORM.balance + amount)
            .returning(UserORM.balance)
        )

        new_balance = self.db.execute(query).scalar_one_or_none()
        return new_balance

    def commit(self) -> None:
        self.db.commit()