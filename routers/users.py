from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/users", tags=["Users"])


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


users = [
    {"id": 1, "name": "Ali", "age": 18},
    {"id": 2, "name": "Umar", "age": 20},
    {"id": 3, "name": "Hasan", "age": 18},
    {"id": 4, "name": "Aziz", "age": 25},
]


@router.get("")
async def get_users(age: int | None = None):
    if age is not None:
        return [user for user in users if user["age"] == age]
    return users


@router.post(
    "",
    status_code=201,
)
async def post_user(user: UserCreate):

    if any(u.get("email") == user.email for u in users):
        raise HTTPException(status_code=409, detail="Email already exists")

    new_user = user.model_dump()

    new_user["id"] = max((u["id"] for u in users), default=0) + 1

    users.append(new_user)

    return new_user


@router.put("/{user_id}")
async def put_user(user_id: int, user: UserCreate):
    for index, u in enumerate(users):
        if u["id"] == user_id:
            updated_user = user.model_dump()
            updated_user["id"] = user_id
            users[index] = updated_user
            return updated_user
    raise HTTPException(status_code=404, detail="user not found")


@router.patch("/{user_id}")
async def patch_user(user_id: int, user: UserUpdate):
    for u in users:
        if u["id"] == user_id:
            data_user = user.model_dump(exclude_unset=True)
            u.update(data_user)
            return u
    raise HTTPException(status_code=404, detail="User not found")


@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int):
    for index, user in enumerate(users):
        if user["id"] == user_id:
            users.pop(index)
            return
    raise HTTPException(status_code=404, detail="User not found")
