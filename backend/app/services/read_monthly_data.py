from app.services.db import db

def get_month_comparison(channel_id: str, prev_month: str, curr_month: str):
    prev = db.monthly_analytics.find_one(
        {"channel_id": channel_id, "month": prev_month},
        {"_id": 0}
    )
    curr = db.monthly_analytics.find_one(
        {"channel_id": channel_id, "month": curr_month},
        {"_id": 0}
    )

    if not prev or not curr:
        raise ValueError("Missing monthly data")

    return prev, curr

from app.services.db import db


def get_latest_two_months(channel_id: str):
    data = list(
        db.monthly_analytics.find(
            {"channel_id": channel_id},
            {"_id": 0}
        ).sort("month", 1)
    )

    if len(data) < 2:
        raise ValueError("Not enough monthly data")

    return data[-2], data[-1]
