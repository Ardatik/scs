import redis.asyncio as redis
from main.settings import settings

redis_client = redis.from_url(
    settings.REDIS_URL, decode_responses=True, encoding="utf-8"
)
