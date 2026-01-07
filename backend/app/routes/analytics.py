from fastapi import APIRouter, Request
from app.services.db import db

router = APIRouter(prefix="/analytics")

@router.get("/list")
def list_analytics(request: Request):
    channel_id = request.session.get("channel_id")
    if not channel_id:
        return {"analytics": []}

    data = list(
        db.monthly_analytics.find(
            {"channel_id": channel_id},
            {"_id": 0}
        )
    )
    return {"analytics": data}
