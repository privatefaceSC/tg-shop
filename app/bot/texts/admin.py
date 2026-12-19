from app.bot.telegram import Member
from app.services.admin import MAX_BALANCE, CreditError


PANEL = (
    "👑 ПАНЕЛЬ АДМИНИСТРАТОРА\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "Здесь можно начислить снежинки участникам "
    "и посмотреть заявки.\n\n"
    "Выберите действие 👇"
)

ORDERS = (
    "📋 ЗАЯВКИ\n"
    "━━━━━━━━━━━━━━━━━━\n\n"
    "Здесь будут отображаться заявки участников."
)

SELECT_MEMBER = "Выберите участника для начисления:"
NO_MEMBERS = "В базе пока нет зарегистрированных участников."
EXPIRED_SELECTION = "Этот список устарел. Откройте начисление заново."
MEMBER_NOT_FOUND = "Участник не найден в базе."

BALANCE_LIMIT = f"{MAX_BALANCE:,}".replace(",", " ")
CREDIT_ERRORS = {
    CreditError.USER_NOT_FOUND: "❌ Участник не найден. Выберите участника заново.",
    CreditError.INVALID_AMOUNT: "❌ Количество снежинок должно быть больше нуля.",
    CreditError.BALANCE_LIMIT: f"❌ Баланс после начисления не может превышать {BALANCE_LIMIT} ❄️.",
}


def member_button(member: Member) -> str:
    if member.username:
        return f"@{member.username}"
    return f"{member.full_name or 'Участник'} · {member.telegram_id}"


def member_details(member: Member) -> str:
    name = f"@{member.username}" if member.username else member.full_name or "не указано"
    return f"🆔 Telegram ID: {member.telegram_id}\n👤 Участник: {name}"


def enter_amount(member: Member, balance: int) -> str:
    return (
        "Введите количество снежинок для начисления:\n\n"
        f"{member_details(member)}\n"
        f"💎 Текущий баланс: {balance} ❄️"
    )


def confirmation(member: Member, balance: int, amount: int) -> str:
    return (
        "❄️ ПОДТВЕРЖДЕНИЕ НАЧИСЛЕНИЯ\n\n"
        f"{member_details(member)}\n"
        f"💎 Баланс: {balance} ❄️\n\n"
        f"Количество: {amount} ❄️\n\n"
        "Всё верно?"
    )


def notification(amount: int, balance: int) -> str:
    return f"❄️ Вам начислено {amount} снежинок!\n💎 Ваш баланс: {balance} ❄️"


def success(member: Member, amount: int, balance: int, notified: bool) -> str:
    status = (
        "📨 Участнику отправлено уведомление."
        if notified
        else "⚠️ Уведомление участнику отправить не удалось."
    )
    return (
        "✅ Снежинки начислены\n\n"
        f"{member_details(member)}\n\n"
        f"Начислено: {amount} ❄️\n"
        f"💎 Новый баланс: {balance} ❄️\n\n"
        f"{status}"
    )
