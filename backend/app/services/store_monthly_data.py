from app.services.db import db
from app.models.monthly_analytics import build_monthly_doc

def store_monthly_analytics(
    channel_id: str,
    month: str,
    kpis: dict,
    content_output: dict,
    community: dict,
    traffic_sources: dict,
    audience: dict,
    revenue: dict,
    playlists: list
):
    doc = build_monthly_doc(
        channel_id=channel_id,
        month=month,
        kpis=kpis,
        content_output=content_output,
        community=community,
        traffic_sources=traffic_sources,
        audience=audience,
        revenue=revenue,
        playlists=playlists
    )

    db.monthly_analytics.update_one(
        {"channel_id": channel_id, "month": month},
        {"$set": doc},
        upsert=True
    )
