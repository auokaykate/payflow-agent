from langchain.tools import tool
from obligations_tool import get_obligations
from currency_tool import convert_currency


@tool
def get_obligations_tool(status: str = None, category: str = None) -> list[dict]:
    """
    Возвращает список финансовых обязательств пользователя (подписки, платежи).
    Можно отфильтровать по статусу (active, cancelled, paused)
    и/или по категории (subscription, utility, insurance, loan).
    Если параметр не указан — фильтр по нему не применяется.
    """
    return get_obligations(status=status, category=category)


@tool
def convert_currency_tool(amount: float, from_currency: str, to_currency: str) -> float:
    """
    Конвертирует сумму из одной валюты в другую по актуальному курсу.
    Используй эту функцию, когда нужно перевести сумму в единую валюту
    для сравнения или суммирования.
    """
    return convert_currency(amount, from_currency, to_currency)
