from fastapi import FastAPI
from src.routers.user import router as user_router

app = FastAPI(title="Lab 5 Users Service")
app.include_router(user_router)