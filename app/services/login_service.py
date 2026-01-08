from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.user import User
from app.core.security import create_access_token
from app.utils.encryption_hashing import verify_password
from app.core.exceptions import AppException


async def login_user(
    username: str,
    password: str,
    db: AsyncSession,
) -> dict:
    result = await db.execute(
        select(User).where(User.username == username)
    )
    user = result.scalars().first()

    if not user:
        raise AppException(
            message="User not found",
            code="NOT_FOUND",
            status_code=401,
        )

    if not verify_password(password, user.hashed_password):
        raise AppException(
            message="Invalid credentials",
            code="UNAUTHORIZED",
            status_code=401,
        )

    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer",
    }

