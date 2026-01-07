# app/services/scheduler.py

from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
from app.services.db import db
from app.services.read_monthly_data import get_latest_two_months
from app.services.ai_engine import generate_ai_insights
from app.services.pdf_builder import generate_pdf
from app.services.email_service import send_pdf_email
import os

scheduler = BackgroundScheduler()


# -----------------------------
# START SCHEDULER (called in main)
# -----------------------------
def start_scheduler():
    if not scheduler.running:
        scheduler.start()


# -----------------------------
# REMOVE ALL JOBS FOR CHANNEL
# -----------------------------
def remove_all_jobs_for_channel(channel_id: str):
    jobs = scheduler.get_jobs()
    for job in jobs:
        if job.id.startswith(f"report_{channel_id}"):
            scheduler.remove_job(job.id)

    db.scheduled_reports.delete_many({"channel_id": channel_id})


# -----------------------------
# ACTUAL JOB FUNCTION
# -----------------------------
def run_report_job(channel_id: str, email: str):
    # 🔁 Dynamically fetch latest two months AT RUNTIME
    prev, curr = get_latest_two_months(channel_id)

    ai = generate_ai_insights(prev, curr)

    curr_month = curr["month"]
    pdf_path = f"reports/{channel_id}_{curr_month}.pdf"

    generate_pdf(pdf_path, prev, curr, ai)

    send_pdf_email(
        to_email=email,
        subject=f"YouTube Analytics Report – {curr_month}",
        body="Your automated monthly YouTube analytics report is attached.",
        pdf_path=pdf_path
    )


# -----------------------------
# SCHEDULE JOB
# -----------------------------
def schedule_report_job(channel_id: str, email: str, interval_minutes: int):
    job_id = f"report_{channel_id}"

    scheduler.add_job(
        func=run_report_job,
        trigger="interval",
        minutes=interval_minutes,
        args=[channel_id, email],
        id=job_id,
        replace_existing=True
    )

    db.scheduled_reports.insert_one({
        "channel_id": channel_id,
        "email": email,
        "frequency": f"{interval_minutes}min",
        "job_id": job_id,
        "created_at": datetime.utcnow()
    })


from apscheduler.schedulers.background import BackgroundScheduler
from app.services.db import db
from app.services.monthly_auto_ingest import ingest_missing_months_for_channel

scheduler = BackgroundScheduler()


def daily_auto_ingest():
    print("⏰ DAILY AUTO INGEST TRIGGERED")
    channels = db.youtube_channels.find({})
    for ch in channels:
        print("📡 Checking channel:", ch["channel_id"])
        ingest_missing_months_for_channel(ch["channel_id"])


def start_scheduler():
    scheduler.add_job(
        daily_auto_ingest,
        trigger="interval",
        hours=24,
        id="daily_auto_ingest",
        replace_existing=True
    )
    scheduler.start()
