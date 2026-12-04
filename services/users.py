from schemas.users import UserCreate, UserUpdate

users = [
    {"id": 1, "name": "Ali", "age": 18, "email": "ali@example.com", "is_active": True},
    {
        "id": 2,
        "name": "Umar",
        "age": 20,
        "email": "umar@example.com",
        "is_active": True,
    },
    {
        "id": 3,
        "name": "Hasan",
        "age": 18,
        "email": "hasan@example.com",
        "is_active": True,
    },
    {
        "id": 4,
        "name": "Aziz",
        "age": 25,
        "email": "aziz@example.com",
        "is_active": False,
    },
]


def get_all_users():
    return users


def get_user_by_id(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user

    return None


def post_user_service(user: UserCreate):
    if any(u.get("email") == user.email for u in users):
        return None
    new_user = user.model_dump()
    new_user["id"] = max((u["id"] for u in users), default=0) + 1
    users.append(new_user)
    return new_user


def put_user_service(user: UserCreate, user_id: int):
    target_index = None
    for index, u in enumerate(users):
        if u["id"] == user_id:
            target_index = index
            break

    if target_index is None:
        return None

    normalized_email = user.email.lower()
    email_taken = any(
        u["id"] != user_id and u["email"].lower() == normalized_email
        for u in users
    )
    if email_taken:
        raise ValueError("User with this email already exists")

    update_user = user.model_dump()
    update_user["id"] = user_id
    users[target_index] = update_user
    return update_user


def patch_user_service(user: UserUpdate, user_id: int):
    for u in users:
        if user_id == u["id"]:
            update_user = user.model_dump(exclude_unset=True)
            if any(value is None for value in update_user.values()):
                raise ValueError("User fields cannot be null")
            email = update_user.get("email")
            if email is not None and any(
                other["id"] != user_id and other["email"] == email for other in users
            ):
                raise ValueError("Email already exists")
            u.update(update_user)
            return u
    return None


def delete_user_service(user_id: int):
    for index, u in enumerate(users):
        if u["id"] == user_id:
            result = users.pop(index)
            return result
    return None
