from fastapi import APIRouter, Depends
from fastapi.exceptions import HTTPException
from services.circuit_breaker import CircuitBreaker
from services.redis import RedisClient
import httpx


router = APIRouter(
    prefix="/dispatcher",
    tags=["dispatcher"],
)

redis_client = RedisClient()
cb = CircuitBreaker(redis_client=redis_client)

def get_cb():
    return cb

@router.get("/test_cb")
def test_cb(
    cb: CircuitBreaker = Depends(get_cb),
    fail_rate: float = 0.5,
    latency_ms: int = 200
):
    cb.call(
        lambda: httpx.get(
            f"http://localhost:8000/unstable/?fail_rate={fail_rate}&latency_ms={latency_ms}"
        ).raise_for_status()
    )
    return {"status": "ok", "message": "Solicitud exitosa"}