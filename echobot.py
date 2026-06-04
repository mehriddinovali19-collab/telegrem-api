import time 
import requests
from config import Token 


def get_updates(offset: int | None = None):
    url = f"https://api.telegram.org/bot{Token}/getUpdates"
    params = {"offset": offset}
    respose = requests.get(url, params=params)
    if respose.status_code == 200:
        return respose.json()['result']
    
    raise Exception ("Bad Requeats")


def send_message(chat_id: int, text: str):
    url = f"https://api.telegram.org/bot{Token}/sendMessage"
    params = {"chat_id": chat_id, "text": text}
    requests.get(url, params=params)


def send_photo(chat_id: int, photo: str):
    url = f"https://api.telegram.org/bot{Token}/sendPhoto"
    params = {'chat_id': chat_id, 'photo': photo}
    requests.get(url, params=params)


def send_audio(chat_id: int, audio: str):
    url = f"https://api.telegram.org/bot{Token}/sendAudio"
    params = {'chat_id': chat_id, 'audio': audio}
    requests.get(url, params=params)


def send_voice(chat_id: int, voice: str):
    url = f"https://api.telegram.org/bot{Token}/sendVoice"
    params = {'chat_id': chat_id, 'voice': voice}
    requests.get(url, params=params)


def send_document(chat_id: int, document: str):
    url = f"https://api.telegram.org/bot{Token}/sendDocument"
    params = {'chat_id': chat_id, 'document': document}
    requests.get(url, params=params)


def send_video(chat_id: int, video: str):
    url = f"https://api.telegram.org/bot{Token}/sendVideo"
    params = {'chat_id': chat_id, 'video': video}
    requests.get(url, params=params)


def send_animation(chat_id: int, animation: str):
    url =  f"https://api.telegram.org/bot{Token}/sendAnimation"
    params = {'chat_id': chat_id, 'animation': animation}
    requests.get(url,params=params )



def send_video_Note(chat_id: int, video_note: str):
    url =  f"https://api.telegram.org/bot{Token}/sendVideoNote"
    params = {'chat_id': chat_id, 'video_note': video_note}
    requests.get(url,params=params )


def send_location(chat_id: int, latitude: float, longitude= float):
    url = f"https://api.telegram.org/bot{Token}/sendLocation"
    params = {'chat_id': chat_id, 'latitude': latitude, 'longitude': longitude }
    requests.get(url,params=params )

def send_contact(chat_id: int, phone_number: str, first_name: str):
    url = f"https://api.telegram.org/bot{Token}/sendContact"
    params = {'chat_id': chat_id, 'phone_number': phone_number, 'first_name': first_name }
    requests.get(url,params=params )



def main():
    update_id = None

    while True:
        for update in get_updates(offset=update_id):
            if update.get("message"):
                if update['message'].get("text"):
                    send_message(chat_id=update["message"]["chat"]["id"],
                                 text=update["message"]["text"],
                                 )
                elif update['message'].get('photo'):
                    send_photo(chat_id= update["message"]["chat"]["id"],
                               photo=update["message"]["photo"][0]['file_id']
                               )
                elif update['message'].get('audio'):
                    send_audio(chat_id= update['message']["chat"]["id"],
                               audio= update["message"]["audio"]["file_id"]
                               )
                elif update['message'].get('voice'):
                    send_voice(chat_id= update['message']["chat"]["id"],
                               voice= update["message"]["voice"]["file_id"]
                               )
                elif update['message'].get('document'):
                    send_document(chat_id= update['message']["chat"]["id"],
                               document= update["message"]["document"]["file_id"]
                               )  
                elif update['message'].get('video'):
                    send_video(chat_id= update['message']["chat"]["id"],
                               video= update["message"]["video"]["file_id"]
                               )
                elif update['message'].get('animation'):
                    send_animation(chat_id=update["message"]["chat"]["id"],
                                   animation=update["message"]["animation"]["file_id"]
                                    )
                elif update['message'].get('video_note'):
                    send_video_Note(chat_id=update["message"]["chat"]["id"],
                                    video_note=update["message"]["video_note"]["file_id"]
                                    )
                elif update['message'].get('location'):
                    send_location(chat_id=update["message"]["chat"]["id"],
                                  latitude=update['message']['location']['latitude'], longitude= update['message']['location']['longitude'] 
                                  )
                elif update['message'].get('contact'):
                    send_contact(chat_id=update["message"]["chat"]["id"],
                                 phone_number= update['message']['contact']['phone_number'], 
                                 first_name= update['message']['contact']['first_name']
                                 )
                    

                    



            update_id = update["update_id"] + 1
        
        time.sleep(1)


main()

