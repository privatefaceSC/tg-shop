from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.models.user import UserORM


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_user(self, telegram_id) -> UserORM | None:
        return self.db.scalars(select(UserORM).where(UserORM.telegram_id == telegram_id)).one_or_none()

    def add(self, telegram_id) -> None:
        self.db.add(UserORM(telegram_id=telegram_id, balance=0))
    def commit(self) -> None:
        self.db.commit()

    def get_balance(self, telegram_id: int) -> int:
        return self.db.scalars(select(UserORM.balance).where(UserORM.telegram_id == telegram_id)).one()

    def reduce_balance(self, telegram_id: int, amount: int) -> bool:
        query = (
            update(UserORM)
            .where(
                UserORM.telegram_id == telegram_id,
                UserORM.balance >= amount,
            )
            .values(balance=UserORM.balance - amount)
            .returning(UserORM.telegram_id)
        )
        updated_user_id = self.db.execute(query).scalar_one_or_none()

        if updated_user_id is None:
            return False

        return True

    def get_all_telegram_ids(self) -> list[int]:
        query = self.db.scalars(select(UserORM.telegram_id).order_by(UserORM.telegram_id)).all()
        return list(query)