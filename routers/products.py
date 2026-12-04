from fastapi import APIRouter, HTTPException

from schemas.products import ProductCreate, ProductResponse, ProductUpdate
from services.products import (
    delete_product_service,
    get_all_products,
    get_product_by_id,
    patch_product_service,
    post_product_service,
    put_product_service,
)

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", response_model=list[ProductResponse])
async def get_products():
    return get_all_products()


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
    result = put_product_service(product_id=product_id, product=product)
    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return result


@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: int):
    result = delete_product_service(product_id)
    if not result:
        raise HTTPException(status_code=404, detail="Product not found")


@router.patch("/{product_id}", response_model=ProductResponse)
async def patch_product(product_id: int, product: ProductUpdate):
    result = patch_product_service(product_id, product)
    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return result