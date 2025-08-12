from fastapi import APIRouter

from app.api.v1.endpoints import auth, sales, anomalies, users

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(sales.router, prefix="/sales", tags=["sales"])
api_router.include_router(anomalies.router, prefix="/anomalies", tags=["anomalies"])