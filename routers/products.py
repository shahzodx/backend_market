from fastapi import APIRouter, HTTPException

from schemas.products import *
from services.products import *

router = APIRouter(prefix="/products", tags=["Products"])


# @router.get("", response_model=list[ProductResponse])
# async def get_products(
#     sort_by: Literal["id", "name", "price"] = "id",
#     sort_order: Literal["asc", "desc"] = "asc",
#     limit: int = Query(default=10, ge=1, le=100),
#     offset: int = Query(default=0, ge=0),
#     category: str | None = Query(default=None, min_length=3, max_length=30),
#     max_price: int | None = Query(default=None, ge=0),
#     min_price: int | None = Query(default=None, ge=0),
#     name: str | None = Query(default=None, min_length=2, max_length=50),
# ):
#     result = products

#     if category is not None:
#         result = [
#             product for product in result if product["category"] == category.lower()
#         ]

#     if max_price is not None:
#         result = [product for product in result if product["price"] <= max_price]

#     if min_price is not None:
#         result = [product for product in result if product["price"] >= min_price]

#     if min_price is not None and max_price is not None and min_price > max_price:
#         raise HTTPException(
#             status_code=400, detail="min_price cannot be greater than max_price"
#         )

#     if name is not None:
#         result = [
#             product for product in result if name.lower() in product["name"].lower()
#         ]

#     result = sorted(
#         result, key=lambda product: product[sort_by], reverse=sort_order == "desc"
#     )

#     return result[offset : offset + limit]


@router.get("", response_model=ProductResponse)
async def get_prodcuts():
    result = get_all_products()
    return result


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int):
    product = get_product_by_id(product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@router.post("", status_code=201, response_model=ProductResponse)
async def post_product(product: ProductCreate):
    result = post_product_service(product)
    if result is None:
        raise HTTPException(status_code=409, detail="Product already exists")
    return result


@router.put("/{product_id}", response_model=ProductResponse)
async def put_product(product_id: int, product: ProductCreate):

    result = put_product_service(product=product, product_id=product_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return result


@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: int):
    result = delete_product_service(product_id)
    if not result:
        raise HTTPException(status_code=404, detail="Product not found")
