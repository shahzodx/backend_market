from typing import Literal

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

router = APIRouter(prefix="/products", tags=["Products"])


products = [
    {"id": 1, "name": "iPhone", "category": "phone", "price": 1000},
    {"id": 2, "name": "MacBook", "category": "laptop", "price": 1500},
    {"id": 3, "name": "Samsung", "category": "phone", "price": 800},
    {"id": 4, "name": "Lenovo", "category": "laptop", "price": 700},
]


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


@router.get("", response_model=list[ProductResponse])
async def get_products(
    sort_by: Literal["id", "name", "price"] = "id",
    sort_order: Literal["asc", "desc"] = "asc",
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    category: str | None = Query(default=None, min_length=3, max_length=30),
    max_price: int | None = Query(default=None, ge=0),
    min_price: int | None = Query(default=None, ge=0),
    name: str | None = Query(default=None, min_length=2, max_length=50),
):
    result = products

    if category is not None:
        result = [
            product for product in result if product["category"] == category.lower()
        ]

    if max_price is not None:
        result = [product for product in result if product["price"] <= max_price]

    if min_price is not None:
        result = [product for product in result if product["price"] >= min_price]

    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(
            status_code=400, detail="min_price cannot be greater than max_price"
        )

    if name is not None:
        result = [
            product for product in result if name.lower() in product["name"].lower()
        ]

    result = sorted(
        result, key=lambda product: product[sort_by], reverse=sort_order == "desc"
    )

    return result[offset : offset + limit]


@router.get("/{product_id}", response_model=ProductResponse)
async def get_produtc(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


@router.post("", status_code=201, response_model=ProductResponse)
async def post_product(product: ProductCreate):
    for p in products:
        if p["name"].lower() == product.name.lower():
            raise HTTPException(status_code=409, detail="Product already exists")

    new_product = product.model_dump()

    new_product["id"] = max((p["id"] for p in products), default=0) + 1

    products.append(new_product)

    return new_product


@router.put("/{product_id}", response_model=ProductResponse)
async def put_product(product_id: int, product: ProductCreate):
    for index, p in enumerate(products):
        if p["id"] == product_id:
            updated_product = product.model_dump()
            updated_product["id"] = product_id

            products[index] = updated_product

            return updated_product

    raise HTTPException(status_code=404, detail="Product not found")


@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
            return
    raise HTTPException(status_code=404, detail="Product not found")
