from fastapi import APIRouter
from app.core.security import create_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
def login():
    token = create_token({"user": "admin"})
    return {"access_token": token}