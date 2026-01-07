from datetime import datetime
from fastapi import APIRouter, Request
from app.services.db import db
from app.services.openai_service import generate_report
from app.services.ai_engine import generate_ai_insights
from app.services.pdf_builder import generate_pdf
from app.services.read_monthly_data import get_month_comparison
from app.services.email_service import send_pdf_email
from app.services.scheduler import schedule_report_job
from app.services.scheduler import remove_all_jobs_for_channel
from fastapi import HTTPException
from pydantic import BaseModel


class ScheduleReportRequest(BaseModel):
    email: str
    frequency: str


router = APIRouter(prefix="/reports")

@router.post("/generate")
def generate_monthly_report(
    request: Request,
    currentMonth: str,
    previousMonth: str
):
    channel_id = request.session.get("channel_id")
    if not channel_id:
        raise HTTPException(status_code=401, detail="Not authenticated")

    curr = db.monthly_analytics.find_one(
        {"channel_id": channel_id, "month": currentMonth},
        {"_id": 0}
    )
    prev = db.monthly_analytics.find_one(
        {"channel_id": channel_id, "month": previousMonth},
        {"_id": 0}
    )

    if not curr or not prev:
        raise HTTPException(status_code=404, detail="Monthly data not found")

    report = generate_report(prev, curr)

    db.reports.insert_one({
        "channel_id": channel_id,
        "month": currentMonth,
        "comparisonWith": previousMonth,
        "summary": report,
        "created_at": datetime.utcnow()
    })

    return {"status": "success"}


@router.get("/latest")
def get_latest_report(request: Request):
    channel_id = request.session.get("channel_id")
    if not channel_id:
        return None

    return db.reports.find_one(
        {"channel_id": channel_id},
        {"_id": 0},
        sort=[("month", -1)]
    )

@router.get("/generate-pdf")
def generate_pdf_report(channelId: str, prevMonth: str, currMonth: str):
    prev, curr = get_month_comparison(channelId, prevMonth, currMonth)
    ai = generate_ai_insights(prev, curr)

    path = f"reports/{channelId}_{currMonth}.pdf"
    generate_pdf(path, prev, curr, ai)


    return {"status": "success", "file": path}

@router.get("/generate-and-email-pdf")
def generate_and_email_pdf(
    channelId: str,
    prevMonth: str,
    currMonth: str,
    email: str
):
    prev, curr = get_month_comparison(channelId, prevMonth, currMonth)
    ai = generate_ai_insights(prev, curr)

    pdf_path = f"reports/{channelId}_{currMonth}.pdf"
    generate_pdf(pdf_path, prev, curr, ai)

    send_pdf_email(
        to_email=email,
        subject=f"YouTube Analytics Report – {currMonth}",
        body="Your monthly YouTube analytics report is attached.",
        pdf_path=pdf_path
    )
    return {"status": "PDF generated and emailed successfully"}


@router.post("/schedule")
def schedule_report(data: ScheduleReportRequest, request: Request):
    print("SCHEDULE PAYLOAD:", data)

    channel_id = request.session.get("channel_id")
    email = data.email
    frequency = data.frequency.strip().lower()

    if not channel_id or not email or not frequency:
        raise HTTPException(status_code=400, detail="YouTube channel not connected")

    # 1️⃣ Clear existing jobs
    remove_all_jobs_for_channel(channel_id)

    frequency_map = {
    "5min": 5,
    "10min": 10,
    "hourly": 60,
    "monthly": 28 * 24 * 60
}

    if frequency not in frequency_map:
        raise HTTPException(status_code=400, detail="Invalid frequency")

    interval_minutes = frequency_map[frequency]

    # 3️⃣ Schedule job
    schedule_report_job(channel_id, email, interval_minutes)

    return {"message": "Report scheduled successfully"}


@router.post("/unschedule")
def unschedule_report(request: Request):
    channel_id = request.session.get("channel_id")

    if not channel_id:
        raise HTTPException(status_code=401, detail="Not authenticated")

    # 1️⃣ Stop all running APScheduler jobs for this channel
    remove_all_jobs_for_channel(channel_id)

    # 2️⃣ Mark schedules inactive in MongoDB (if you store them)
    db.report_schedules.update_many(
        {"channel_id": channel_id, "active": True},
        {"$set": {"active": False}}
    )

    return {
        "status": "success",
        "message": "All scheduled reports stopped"
    }
