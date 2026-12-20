from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "application": "EVABOT",
        "message": "EVABOT API is running successfully"
    }