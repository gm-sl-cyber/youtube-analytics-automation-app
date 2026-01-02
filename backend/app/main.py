from fastapi import FastAPI
from app.config import APP_NAME
from app.routes.health import router as health_router

app = FastAPI(title=APP_NAME)
app.include_router(health_router)

@app.get("/")
def root():
    return {"message": "Backend is running"}
