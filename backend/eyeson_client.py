import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("EYESON_API_KEY")

url = "https://api.eyeson.team/rooms"

headers = {
    "Authorization": API_KEY
}

payload = {
    "user": {
        "name": "Csaba"
    }
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print(response.status_code)


data = response.json()

print("\nROOM CREATED\n")

print("ROOM ID:")
print(data["room"]["id"])

print("\nHOST LINK:")
print(data["links"]["gui"])

print("\nGUEST LINK:")
print(data["links"]["guest_join"])

print("\nWEBSOCKET:")
print(data["links"]["websocket"])