from fastapi import FastAPI

from app.api.endpoints import health, profile, policies, holidays

app = FastAPI(
    title="EVABOT Employee API",
    description="HGS AI Employee Assistant API",
    version="1.0.0"
)

app.include_router(health.router)
app.include_router(profile.router, prefix="/api/v1", tags=["Employee Profile"])
app.include_router(policies.router, prefix="/api/v1", tags=["Policies"])
app.include_router(holidays.router, prefix="/api/v1", tags=["Holidays"])