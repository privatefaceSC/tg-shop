from sqlalchemy.orm import Session

from app.repositories.user import UserRepository



class UserServices:
    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

    def register_user(self, telegram_id: int) -> None:
        if self.user_repository.get_by_user(telegram_id=telegram_id):
            return
        self.user_repository.add(telegram_id)
        self.user_repository.commit()

    def examination_user(self, telegram_id: int) -> bool:
        user = self.user_repository.get_by_user(telegram_id=telegram_id)
        if not user:
            return False
        return True

    def examination_exchange(self, telegram_id: int, exchange_price: int, name_product: str) -> str | None:
        user = self.user_repository.get_by_user(telegram_id=telegram_id)
        if user is None:
            return "❌ Пользователь не найден. Отправьте /start."

        if exchange_price < 500:
            return ("❌ Минимальная сумма обмена 500❄️\n\n"
                             "Введи сумму от 500 баллов.")
        elif user.balance < exchange_price:
            return "❌ Недостаточно средств"
        elif name_product == "⭐️ Telegram Stars" and exchange_price % 2 != 0:
            return (
                "❌ Для обмена на звёзды введи чётное количество снежинок.\n"
                "Например: 500, 502 или 504."
            )
        else:
            return None

    def conversion(self, exchange_price, name_product) -> int:

        if name_product == "⭐️ Telegram Stars":
            return exchange_price // 2
        else:
            return exchange_price

    def pay(self, telegram_id: int, price: int) -> bool:
        if self.user_repository.reduce_balance(
            telegram_id=telegram_id,
            amount=price,
        ):
            self.user_repository.commit()
            return True
        return False

    def view_balance(self, telegram_id: int) -> int | None:
        user = self.user_repository.get_by_user(telegram_id=telegram_id)
        if user is None:
            return None
        return user.balance


    def get_all_telegram_ids(self) -> list[int]:
        return self.user_repository.get_all_telegram_ids()
