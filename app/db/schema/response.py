from typing import Generic, Optional, TypeVar, List
from pydantic import BaseModel
from pydantic.generics import GenericModel
T = TypeVar("T")


class SuccessResponse(GenericModel, Generic[T]):
    success: bool = True
    message: str
    data: Optional[T] = None
