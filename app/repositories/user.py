from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session, sessionmaker

from app.models import UserORM


class UserRepository:
    def __init__(self, sessions: sessionmaker[Session]) -> None:
        self.sessions = sessions

    def register(self, telegram_id: int) -> None:
        query = (
            insert(UserORM)
            .values(telegram_id=telegram_id, balance=0)
            .on_conflict_do_nothing(index_elements=[UserORM.telegram_id])
        )
        with self.sessions.begin() as db:
            db.execute(query)

    def get_balance(self, telegram_id: int) -> int | None:
        query = select(UserORM.balance).where(UserORM.telegram_id == telegram_id)
        with self.sessions() as db:
            return db.scalar(query)

    def get_all_telegram_ids(self) -> list[int]:
        query = select(UserORM.telegram_id).order_by(UserORM.telegram_id)
        with self.sessions() as db:
            return list(db.scalars(query))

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
        with self.sessions.begin() as db:
            return db.scalar(query) is not None

    def add_balance(self, telegram_id: int, amount: int, max_balance: int) -> int | None:
        query = (
            update(UserORM)
            .where(
                UserORM.telegram_id == telegram_id,
                UserORM.balance <= max_balance - amount,
            )
            .values(balance=UserORM.balance + amount)
            .returning(UserORM.balance)
        )
        with self.sessions.begin() as db:
            return db.scalar(query)
