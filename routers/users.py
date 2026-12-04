from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.users import UserCreate, UserResponse, UserUpdate
from services.users import (
    delete_user_service,
    get_all_users,
    patch_user_service,
    post_user_service,
    put_user_service,
)

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"message": "Database session created"}


@router.get("", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return get_all_users(db=db)


@router.post(
    "",
    status_code=201,
    response_model=UserResponse,
)
def post_user(user: UserCreate, db: Session = Depends(get_db)):
    result = post_user_service(db=db, user=user)
    if result is None:
        raise HTTPException(status_code=409, detail="Email already exists")
    return result


@router.put("/{user_id}", response_model=UserResponse)
def put_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    try:
        result = put_user_service(db=db, user=user, user_id=user_id)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    if result is None:
        raise HTTPException(status_code=404, detail="User not found")
    return result


@router.patch("/{user_id}", response_model=UserResponse)
def patch_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    try:
        result = patch_user_service(db=db, user=user, user_id=user_id)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    if result is None:
        raise HTTPException(status_code=404, detail="User not found")
    return result


@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    result = delete_user_service(db=db, user_id=user_id)
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
