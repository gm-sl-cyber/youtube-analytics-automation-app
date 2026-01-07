from app.services.db import db
from app.services.youtube_service import fetch_channel_analytics
from app.services.store_monthly_data import store_monthly_analytics
from app.services.date_utils import current_month, next_month, month_to_date_range
from app.services.youtube_oauth import get_access_token_for_channel


def ingest_missing_months_for_channel(channel_id: str):
    # 1️⃣ Find latest stored month
    latest = db.monthly_analytics.find_one(
        {"channel_id": channel_id},
        sort=[("month", -1)]
    )

    if not latest:
        return  # initial ingest already handles this

    last_month = latest["month"]
    today_month = current_month()

    if last_month == today_month:
        return  # up to date ✅

    access_token = get_access_token_for_channel(channel_id)
    if not access_token:
        return

    month = next_month(last_month)

    while month <= today_month:
        start_date, end_date = month_to_date_range(month)

        analytics = fetch_channel_analytics(
            access_token=access_token,
            channel_id=channel_id,
            start_date=start_date,
            end_date=end_date
        )

        store_monthly_analytics(
            channel_id=channel_id,
            month=month,
            kpis=analytics["kpis"],
            content_output=analytics["content_output"],
            community=analytics["community"],
            traffic_sources=analytics["traffic_sources"],
            audience=analytics["audience"],
            revenue=analytics["revenue"],
            playlists=analytics["playlists"]
        )

        month = next_month(month)
