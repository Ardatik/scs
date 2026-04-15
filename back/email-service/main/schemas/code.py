from pydantic import BaseModel, EmailStr


class SendCode(BaseModel):
    email: EmailStr
    code: str
