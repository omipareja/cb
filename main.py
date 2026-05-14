from fastapi import FastAPI
from api.dispatcher import router
from api.unstable_sevice import router as unstable_router

app = FastAPI(
    title="CB Project API",
    version="0.1.0",
)

app.include_router(
    router=router,
    prefix="/api/v1",
)

app.include_router(
    router=unstable_router,
    prefix=""
)