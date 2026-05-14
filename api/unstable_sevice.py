import asyncio
import random
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/unstable",
    tags=["unstable"],
)


@router.get("/")
async def unstable_endpoint(fail_rate: float = 0.0, latency_ms: int = 100):
    if not 0.0 <= fail_rate <= 1.0:
        print("Fallo simulado 1")
        raise ValueError("fail_rate must be between 0.0 and 1.0")
    
    await asyncio.sleep(latency_ms / 1000.0)
    if random.random() < fail_rate:
        print("Fallo simulado 2")
        raise HTTPException(status_code=500, detail="Fallo simulado")
    return {"status": "ok", "message": "Solicitud exitosa"}