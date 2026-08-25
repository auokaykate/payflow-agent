import requests

def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    
    url = "https://api.frankfurter.app/latest"
    params = {"from": from_currency, "to": to_currency}

    response = requests.get(url, params=params)

    if response.status_code == 404:
        raise ValueError(
            f"Не удалось получить курс {from_currency} -> {to_currency}. "
            f"Возможно, одна из валют не поддерживается API."
        )

    response.raise_for_status()
    data = response.json()
    rate = data["rates"][to_currency]

    return round(amount * rate, 2)