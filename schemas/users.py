from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=18, le=100)
    email: str = Field(min_length=5, max_length=100)
    is_active: bool = Field(default=True)


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=50)
    age: int | None = Field(default=None, ge=18, le=100)
    email: str | None = Field(default=None, min_length=5, max_length=100)
    is_active: bool | None = Field(default=True)


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool
