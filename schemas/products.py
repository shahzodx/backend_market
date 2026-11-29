from pydantic import BaseModel, Field


class ProductResponse(BaseModel):
    id: int
    name: str
    category: str
    price: int


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    category: str = Field(min_length=3, max_length=30)
    price: int = Field(ge=0)


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    category: str | None = Field(default=None, min_length=3, max_length=30)
    price: int | None = Field(default=None, ge=0)
