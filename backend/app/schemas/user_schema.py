from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):

    username: str

    email: EmailStr

    role: str


class UserCreate(UserBase):

    password: str


class UserUpdate(BaseModel):

    username: str | None = None

    email: EmailStr | None = None

    role: str | None = None


class UserResponse(UserBase):

    id: UUID

    created_at: datetime

    model_config = {
        "from_attributes": True
    }