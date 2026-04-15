from fastapi import FastAPI
from main.api import send_mail

app = FastAPI()

app.include_router(send_mail.router)
