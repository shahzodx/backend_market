from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.users import User
from schemas.users import UserCreate, UserUpdate


def get_all_users(db: Session) -> list[User]:
    stmt = select(User).order_by(User.id)
    return list(db.scalars(stmt).all())


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def post_user_service(db: Session, user: UserCreate) -> User | None:
    normalized_email = user.email.strip().lower()
    existing = db.scalar(select(User).where(func.lower(User.email) == normalized_email))
    if existing is not None:
        return None

    new_user = User(
        name=user.name,
        age=user.age,
        email=normalized_email,
        is_active=user.is_active,
    )
    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return None
    db.refresh(new_user)
    return new_user


def put_user_service(db: Session, user: UserCreate, user_id: int) -> User | None:
    db_user = db.get(User, user_id)
    if db_user is None:
        return None

    normalized_email = user.email.strip().lower()
    email_taken = db.scalar(
        select(User).where(
            User.id != user_id,
            func.lower(User.email) == normalized_email,
        )
    )
    if email_taken is not None:
        raise ValueError("User with this email already exists")

    db_user.name = user.name
    db_user.age = user.age
    db_user.email = normalized_email
    db_user.is_active = user.is_active

    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise ValueError("User with this email already exists") from error

    db.refresh(db_user)
    return db_user


def patch_user_service(db: Session, user: UserUpdate, user_id: int) -> User | None:
    db_user = db.get(User, user_id)
    if db_user is None:
        return None

    update_data = user.model_dump(exclude_unset=True)
    if any(value is None for value in update_data.values()):
        raise ValueError("User fields cannot be null")

    if "email" in update_data:
        normalized_email = update_data["email"].strip().lower()
        email_taken = db.scalar(
            select(User).where(
                User.id != user_id,
                func.lower(User.email) == normalized_email,
            )
        )
        if email_taken is not None:
            raise ValueError("Email already exists")
        update_data["email"] = normalized_email

    for field, value in update_data.items():
        setattr(db_user, field, value)

    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise ValueError("Email already exists") from error

    db.refresh(db_user)
    return db_user


def delete_user_service(db: Session, user_id: int) -> bool:
    db_user = db.get(User, user_id)
    if db_user is None:
        return False

    db.delete(db_user)
    db.commit()
    return True
