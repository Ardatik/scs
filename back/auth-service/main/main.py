from fastapi import FastAPI
import uvicorn
from main.api import auth

app = FastAPI()
app.include_router(auth.router)

