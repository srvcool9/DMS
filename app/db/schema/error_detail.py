from typing import Generic, Optional, TypeVar, List
from pydantic import BaseModel
from pydantic.generics import GenericModel
T = TypeVar("T")


class ErrorDetail(BaseModel):
    field: Optional[str] = None
    message: str
