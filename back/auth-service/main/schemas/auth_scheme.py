from datetime import date
from pydantic import BaseModel, EmailStr


class AuthScheme(BaseModel):
    mail: EmailStr
    name: str
    second_name: str
    patronymic_name: str | None
    date_birth: date


class AuthCreate(AuthScheme):
    date_create: date = date.today()


class AuthUpdate(AuthScheme):
    date_update: date = date.today()


class AuthResponse(AuthScheme):
    is_deleted: bool = False
    
class CodeRequest(BaseModel):
    mail: EmailStr

class CodeResponse(BaseModel):
    code: str 
