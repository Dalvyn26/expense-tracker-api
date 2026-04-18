from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime
from models.transaction import CategoryEnum


class TransactionCreate(BaseModel):
    title: str
    amount: float
    category: CategoryEnum = CategoryEnum.other
    description: Optional[str] = None
    date: Optional[datetime] = None

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Title tidak boleh kosong")
        return v

    @field_validator("amount")
    @classmethod
    def amount_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Amount harus lebih dari 0")
        return v


class TransactionUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[CategoryEnum] = None
    description: Optional[str] = None
    date: Optional[datetime] = None

    @field_validator("amount", mode="before")
    @classmethod
    def amount_positive(cls, v):
        if v is not None and v <= 0:
            raise ValueError("Amount harus lebih dari 0")
        return v


class TransactionResponse(BaseModel):
    id: int
    title: str
    amount: float
    category: CategoryEnum
    description: Optional[str]
    date: datetime
    owner_id: int

    model_config = {"from_attributes": True}
