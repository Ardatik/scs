from fastapi import Depends, HTTPException, status, APIRouter
from ..schemas.auth_scheme import CodeRequest
from ..services.send_mail import CodeVerification


router = APIRouter(prefix="/auth", tags=["auth"])
code_verification = CodeVerification()


@router.post("/code")
async def send_code(data: CodeRequest):
    try:
        code = await code_verification.save_pair_mail_code(data.mail)
        await code_verification.send_code_to_mail_service(data.mail, code)
        return {"message": "Код успешно отправлен", "email": data.mail}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Внутренняя ошибка: {str(e)}")
