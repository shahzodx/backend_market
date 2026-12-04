from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=18, le=100)
    email: str = Field(min_length=5, max_length=100)
    is_active: bool = Field(default=True)


class UserUpdate(BaseModel):
    # Fields may be omitted for PATCH, but explicitly passing null is invalid.
    name: str = Field(default=None, min_length=2, max_length=50)  # type: ignore[assignment]
    age: int = Field(default=None, ge=18, le=100)  # type: ignore[assignment]
    email: str = Field(default=None, min_length=5, max_length=100)  # type: ignore[assignment]
    is_active: bool = Field(default=None)  # type: ignore[assignment]


class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str
    is_active: bool
