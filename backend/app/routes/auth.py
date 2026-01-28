from fastapi import APIRouter
from fastapi.responses import RedirectResponse
import os
from urllib.parse import urlencode
from ..config import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REDIRECT_URI
import requests
from fastapi import APIRouter, Request
from app.services.youtube_discovery import get_channel_id
from app.services.ingest_analytics import ingest_last_365_days
from app.services.db import db
from app.services.ingest_analytics import ingest_last_365_days

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.get("/login")
def login():
    params = {
        "client_id": os.getenv("GOOGLE_CLIENT_ID"),
        "redirect_uri": os.getenv("GOOGLE_REDIRECT_URI"),
        "response_type": "code",
        "scope": (
           "openid email profile "
           "https://www.googleapis.com/auth/youtube.readonly "
           "https://www.googleapis.com/auth/yt-analytics.readonly"
       ),

        "access_type": "offline",
        "prompt": "consent"
    }

    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(params)
    return RedirectResponse(url)

def get_google_user_info(access_token: str):
    url = "https://www.googleapis.com/oauth2/v2/userinfo"
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    res = requests.get(url, headers=headers)
    return res.json()


@router.get("/callback")
def callback(request: Request, code: str):
    token_url = "https://oauth2.googleapis.com/token"

    token_res = requests.post(
        token_url,
        data={
            "client_id": GOOGLE_CLIENT_ID,
            "client_secret": GOOGLE_CLIENT_SECRET,
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": GOOGLE_REDIRECT_URI,
        }
    )

    token_data = token_res.json()

    access_token = token_data.get("access_token")
    refresh_token = token_data.get("refresh_token")

    if not access_token:
        raise Exception("Failed to obtain access token from Google")

    # ✅ Store tokens
    request.session["access_token"] = access_token
    request.session["refresh_token"] = refresh_token

    # ✅ Fetch Google profile
    user_info = get_google_user_info(access_token)
    request.session["email"] = user_info.get("email")
    request.session["name"] = user_info.get("name")

    # ✅ Fetch REAL YouTube channel (NO HARDCODE)
    channel = get_channel_id(access_token)
    if not channel or "channel_id" not in channel:
        raise Exception("No YouTube channel found for this account")

    # ✅ Persist channel mapping
    db.youtube_channels.update_one(
        {"channel_id": channel["channel_id"]},
        {
            "$set": {
                "email": user_info["email"],
                "title": channel.get("title")
            }
        },
        upsert=True
    )

    # ✅ Store channel in session (CRITICAL)
    request.session["channel_id"] = channel["channel_id"]

    # ✅ Ingest analytics ONLY AFTER channel is confirmed
    ingest_last_365_days(
        channel_id=channel["channel_id"],
        access_token=access_token
    )

    db.youtube_channels.update_one(
    {"channel_id": channel["channel_id"]},
    {"$set": {
        "email": user_info["email"],
        "title": channel["title"],
        "refresh_token": refresh_token
    }},
    upsert=True
    )


    frontend_url = os.getenv(
    "FRONTEND_URL",
    "https://youtube-analytics-automation.vercel.app"
     )
    return RedirectResponse(frontend_url, status_code=302)


@router.get("/status")
def auth_status(request: Request):
    if "access_token" in request.session:
        return {
            "connected": bool(request.session.get("access_token")),
            "email": request.session.get("email"),
            "name": request.session.get("name"),
        }
    return {
        "connected": False,
        "email": None
    }

@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return {"message": "Logged out"}

