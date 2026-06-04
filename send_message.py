import requests

from config import Token


def send_message(chat_id: int, text: str):
    url = f'https://api.telegram.org/bot{Token}/sendMessage'
    params = {
        'chat_id': chat_id,
        'text': text
    }
    requests.get(url, params=params)


send_message(8525876298, 'laziz')