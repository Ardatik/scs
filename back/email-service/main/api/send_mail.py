from fastapi import APIRouter, Depends, HTTPException
from main.services.send_mail import SendMail
from main.schemas.code import SendCode

router = APIRouter(prefix="/send_mail", tags=["send_mail"])


def service_mail():
    return SendMail()


@router.post("/code_verify")
async def send_code_verify(data: SendCode, service: SendMail = Depends(service_mail)):
    temp = await service.create_message_code_verify(
        recipient_email=data.email, code=data.code
    )
    result = await service.send_mail(recipient_email=data.email, msg=temp)
    if result:
        raise HTTPException(status_code=400, detail=result)
    return {"msg": "Email send!"}
