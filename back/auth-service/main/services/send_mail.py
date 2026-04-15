import random
from settings import settings
from fastapi import HTTPException
from main.services.redis import redis_client
import httpx


class CodeVerification:
    async def _generate_code(self):
        return random.randint(100000, 999999)

    async def save_pair_mail_code(self, email: str):
        code = await self._generate_code()
        await redis_client.setex(email, 300, str(code))
        return code

    async def send_code_to_mail_service(self, email: str, code: int):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    settings.MAIL_SERVICE_URL, json={"email": email, "code": str(code)}
                )
                if response.status_code != 200:
                    raise HTTPException(
                        status_code=502,
                        detail=f"Сервис рассылки недоступен: {response.status_code}",
                    )
            except httpx.RequestError as exc:
                raise HTTPException(
                    status_code=503,
                    detail=f"Невозможно подключиться к сервису рассылки: {exc}",
                )

    async def check_profile_exists(self, email: str):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    settings.MAIL_SERVICE_URL, json={"email": email}
                )
                if response.status_code == 404:
                    return None

                if response.status_code == 200:
                    return True
                
            except httpx.RequestError as exc:
                raise HTTPException(
                    status_code=503,
                    detail=f"Невозможно подключиться к сервису профиля: {exc}",
                )