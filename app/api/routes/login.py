from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.schema.login_user import LoginRequest
from app.services.login_service import login_user



router = APIRouter(prefix="/auth", tags=["Users"])

@router.post("/login")
async def login(
    login: LoginRequest,
    db: Session = Depends(get_db),
):
    return await login_user(
        username=login.username,
        password=login.password,
        db=db
    )

