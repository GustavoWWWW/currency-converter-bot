import requests
import json


class APIException(Exception):
    """Кастомное исключение для ошибок API"""
    pass


class CurrencyConverter:
    @staticmethod
    def get_price(base: str, quote: str, amount: str) -> float:
        """
        Конвертирует amount валюты base в валюту quote
        """
        try:
            amount = float(amount)
        except ValueError:
            raise APIException(f"Неверное количество валюты: {amount}")

        if amount <= 0:
            raise APIException("Количество валюты должно быть больше 0")

        # Получаем курс от ЦБ РФ
        response = requests.get('https://www.cbr-xml-daily.ru/daily_json.js')
        data = response.json()

        # Доступные валюты
        currencies = {
            'рубль': 'RUB',
            'руб': 'RUB',
            'доллар': 'USD',
            'дол': 'USD',
            'евро': 'EUR',
            'eur': 'EUR',
            'usd': 'USD',
            'rub': 'RUB'
        }

        base = base.lower()
        quote = quote.lower()

        if base not in currencies:
            raise APIException(f"Неизвестная валюта: {base}")
        if quote not in currencies:
            raise APIException(f"Неизвестная валюта: {quote}")

        # Конвертация через RUB как базовую валюту
        if currencies[base] == 'RUB':
            base_rate = 1.0
        else:
            base_rate = data['Valute'][currencies[base]]['Value']
            base_rate /= data['Valute'][currencies[base]]['Nominal']

        if currencies[quote] == 'RUB':
            quote_rate = 1.0
        else:
            quote_rate = data['Valute'][currencies[quote]]['Value']
            quote_rate /= data['Valute'][currencies[quote]]['Nominal']

        # Рассчитываем результат
        result = (amount * base_rate) / quote_rate
        return round(result, 2)