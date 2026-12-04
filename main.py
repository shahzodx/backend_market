from fastapi import FastAPI

from routers.products import router as products_router
from routers.users import router as users_router

app = FastAPI()
app.include_router(router=products_router)
app.include_router(router=users_router)


@app.get("/check")
async def check_handler():
    return {"message": "ok"}


