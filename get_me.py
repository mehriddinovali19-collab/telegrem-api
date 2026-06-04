import requests 
from config import Token 

def get_me():
    url = f"https://api.telegram.org/bot{Token}/getMe"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    
    raise Exception('Bad Request')

data = get_me()
print(data)