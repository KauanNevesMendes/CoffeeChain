import requests

DOLLAR_QUOTE_URL = 'https://economia.awesomeapi.com.br/last/USD-BRL'
COFFEE_API_URL = 'https://api.sampleapis.com/coffee/hot'


def get_dollar_quote():
    try:
        response = requests.get(DOLLAR_QUOTE_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get('USDBRL', {}).get('bid')
    except requests.RequestException:
        return None


def get_coffee_inspiration():
    try:
        response = requests.get(COFFEE_API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return []
