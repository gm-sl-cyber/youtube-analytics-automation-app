from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

def get_user_channel(access_token: str):
    creds = Credentials(token=access_token)
    youtube = build("youtube", "v3", credentials=creds)

    response = youtube.channels().list(
        part="id,snippet",
        mine=True
    ).execute()

    items = response.get("items", [])
    if not items:
        return None

    channel = items[0]
    return {
        "channel_id": channel["id"],
        "title": channel["snippet"]["title"]
    }
