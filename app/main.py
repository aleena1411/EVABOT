from fastapi import FastAPI
from app.api.endpoints import health, profile

app = FastAPI(
    title="EVABOT Employee API",
    description="HGS AI Employee Assistant API",
    version="1.0.0"
)

app.include_router(health.router)

app.include_router(
    profile.router,
    prefix="/api/v1",
    tags=["Employee Profile"]
)