from fastapi import APIRouter
from app.services.monthly_auto_ingest import ingest_missing_months_for_channel
from app.services.db import db
from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.get("/test-auto-ingest")
def test_auto_ingest():
    channels = list(db.youtube_channels.find({}))
    if not channels:
        return {"error": "No channels found"}

    ingest_missing_months_for_channel(channels[0]["channel_id"])
    return {"status": "Auto ingest triggered"}