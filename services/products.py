from schemas.products import ProductCreate, ProductUpdate

products = [
    {"id": 1, "name": "iPhone", "category": "phone", "price": 1000},
    {"id": 2, "name": "MacBook", "category": "laptop", "price": 1500},
    {"id": 3, "name": "Samsung", "category": "phone", "price": 800},
    {"id": 4, "name": "Lenovo", "category": "laptop", "price": 700},
]


def get_all_products():
    return products


def get_product_by_id(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return None


def post_product_service(product: ProductCreate):
    for p in products:
        if p["name"].lower() == product.name.lower():
            return None

    new_product = product.model_dump()
    new_product["id"] = max((p["id"] for p in products), default=0) + 1
    products.append(new_product)
    return new_product


def put_product_service(product_id: int, product: ProductCreate):
    for index, p in enumerate(products):
        if p["id"] == product_id:
            updated_product = product.model_dump()
            updated_product["id"] = product_id

            products[index] = updated_product

            return updated_product
    return None


def delete_product_service(product_id: int) -> bool:
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
            return True
    return False


def patch_product_service(product_id: int, product: ProductUpdate):
    for p in products:
        if p["id"] == product_id:
            updated_data = product.model_dump(exclude_unset=True)
            p.update(updated_data)
            return p
    return None
