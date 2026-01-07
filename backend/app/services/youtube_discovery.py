from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

def get_channel_id(access_token: str):
    creds = Credentials(token=access_token)
    youtube = build("youtube", "v3", credentials=creds)

    res = youtube.channels().list(
        part="id,snippet",
        mine=True
    ).execute()

    if not res["items"]:
        raise Exception("No YouTube channel found")

    channel = res["items"][0]
    return {
        "channel_id": channel["id"],
        "title": channel["snippet"]["title"]
    }
