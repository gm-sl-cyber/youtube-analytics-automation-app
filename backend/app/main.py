from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import APP_NAME
from app.routes.health import router as health_router
from app.routes.analytics import router as analytics_router
from app.services import db
from app.routes import reports
from app.routes.auth import router as auth_router
from dotenv import load_dotenv
from starlette.middleware.sessions import SessionMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
from app.services.scheduler import start_scheduler
import os

app = FastAPI(title=APP_NAME)

from starlette.middleware.sessions import SessionMiddleware

app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SESSION_SECRET", "change-me"),
    same_site="none",
    https_only=True
)

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "https://youtube-analytics-automation.vercel.app"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(health_router)
app.include_router(analytics_router)
app.include_router(reports.router)
app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "Backend is running"}


start_scheduler()
