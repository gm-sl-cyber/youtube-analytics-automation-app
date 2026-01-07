import requests
from app.services.db import db
from app.config import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET


def get_access_token_for_channel(channel_id: str):
    channel = db.youtube_channels.find_one({"channel_id": channel_id})
    if not channel or "refresh_token" not in channel:
        return None

    token_url = "https://oauth2.googleapis.com/token"

    res = requests.post(token_url, data={
        "client_id": GOOGLE_CLIENT_ID,
        "client_secret": GOOGLE_CLIENT_SECRET,
        "refresh_token": channel["refresh_token"],
        "grant_type": "refresh_token"
    })

    return res.json().get("access_token")
