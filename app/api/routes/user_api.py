from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.user import User, UserCreate
from app.db.session import get_db
from app.utils.jwt_utils import get_current_user
from app.services.user_service import create_user_service , get_all_active_users_service , get_user_skills
router = APIRouter(prefix="/user", tags=["Users"])


@router.post("/")
async def create_user_route(user: UserCreate, db: AsyncSession = Depends(get_db)):
    new_user = await create_user_service(user, db)
    return new_user

@router.get("/")
async def get_all_active_users_route(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    users = await get_all_active_users_service(db)
    return users

@router.get("/get_skills")
def get_skills():
    skills = get_user_skills()
    return {"skills": skills}




