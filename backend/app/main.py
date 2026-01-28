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

app.add_middleware(
    SessionMiddleware,
    secret_key="SUPER_SECRET_SESSION_KEY",  # move to .env later
    https_only=False  # True in production
)
FRONTEND_URL = os.getenv("FRONTEND_URL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL] if FRONTEND_URL else ["http://localhost:5173"],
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
