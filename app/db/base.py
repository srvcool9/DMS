from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, DateTime, Integer, func
from sqlalchemy.sql import expression


class Base(DeclarativeBase):
    pass


class AuditMixin:
    created_on = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_on = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    created_by = Column(
        Integer,
        nullable=True
    )

    updated_by = Column(
        Integer,
        nullable=True
    )
