from pprint import pprint
import requests
from config import Token

def get_updates():
    url = f"https://api.telegram.org/bot{Token}/getUpdates"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    
    raise Exception("Bad requests")

data = get_updates()
pprint(data)

