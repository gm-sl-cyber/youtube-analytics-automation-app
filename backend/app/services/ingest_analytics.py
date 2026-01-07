from datetime import date, timedelta
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from collections import defaultdict
from app.services.db import db

def ingest_last_365_days(channel_id: str, access_token: str):
    creds = Credentials(token=access_token)

    analytics = build("youtubeAnalytics", "v2", credentials=creds)

    end_date = date.today()
    start_date = end_date - timedelta(days=365)

    response = analytics.reports().query(
        ids=f"channel=={channel_id}",
        startDate=start_date.isoformat(),
        endDate=end_date.isoformat(),
        metrics="views,estimatedMinutesWatched,subscribersGained",
        dimensions="day",
        sort="day"
    ).execute()

    monthly = defaultdict(lambda: {
        "views": 0,
        "watch_time": 0,
        "subscribers": 0
    })

    for row in response.get("rows", []):
        day, views, watch_time, subs = row
        month = day[:7]  # YYYY-MM

        monthly[month]["views"] += int(views)
        monthly[month]["watch_time"] += int(watch_time)
        monthly[month]["subscribers"] += int(subs)

    # Store exactly in YOUR existing Mongo structure
    for month, kpis in monthly.items():
        doc = {
            "channel_id": channel_id,
            "month": month,
            "kpis": {
                "views": kpis["views"],
                "watch_time": kpis["watch_time"],
                "subscribers": kpis["subscribers"],
                "ctr": None
            },
            "content_output": {},
            "community": {},
            "traffic_sources": {},
            "audience": {},
            "revenue": {
                "ads": 0,
                "memberships": 0,
                "super_chat": 0
            },
            "playlists": []
        }

        db.monthly_analytics.update_one(
            {"channel_id": channel_id, "month": month},
            {"$set": doc},
            upsert=True
        )
