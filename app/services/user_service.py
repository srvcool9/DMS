from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models.user import User, UserCreate
from app.utils.encryption_hashing import  hash_password
from app.utils.extract_skills_from_mail import extract_skills_from_email
from app.utils.constants import EMAIL_BODY
from app.core.exceptions import UserAlreadyExistsException


async def create_user_service(user: UserCreate, db: AsyncSession) -> User:

    stmt = select(User).where(User.email == user.email)
    result = await db.execute(stmt)
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise UserAlreadyExistsException()

    new_user = User(
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        hashed_password=hash_password(user.password),
        is_active=True,
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


async def get_all_active_users_service(db: AsyncSession):
    stmt = (
        select(User)
        .where(User.is_active.is_(True))
        .order_by(User.id.desc())
    )
    result = await db.execute(stmt)
    users = result.scalars().all()
    return users

def get_user_skills():
    skills = extract_skills_from_email(EMAIL_BODY)
    return skills