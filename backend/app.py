import os

import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

API_KEY = os.getenv("EYESON_API_KEY")

app = FastAPI(title="Eyeson Room Flow Explorer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Eyeson Room Flow Explorer API is running",
        "status": "ok",
    }


@app.post("/create-room")
def create_room():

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

    data = response.json()

    return {
        "room_id": data["room"]["id"],
        "host_link": data["links"]["gui"],
        "guest_link": data["links"]["guest_join"],
        "websocket": data["links"]["websocket"],
    }