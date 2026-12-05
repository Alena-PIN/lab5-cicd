from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["users"])


class UserCreate(BaseModel):
    username: str
    email: str


class UserUpdate(BaseModel):
    username: str | None = None
    email: str | None = None


USERS_DB: dict[int, dict] = {
    1: {"id": 1, "username": "alice", "email": "alice@example.com"},
}
NEXT_ID = 2


@router.get("/{user_id}", status_code=status.HTTP_200_OK)
def get_user(user_id: int):
    user = USERS_DB.get(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate):
    global NEXT_ID
    user = {"id": NEXT_ID, "username": payload.username, "email": payload.email}
    USERS_DB[NEXT_ID] = user
    NEXT_ID += 1
    return user


@router.put("/{user_id}", status_code=status.HTTP_200_OK)
def update_user(user_id: int, payload: UserUpdate):
    user = USERS_DB.get(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if payload.username is not None:
        user["username"] = payload.username
    if payload.email is not None:
        user["email"] = payload.email
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    if user_id not in USERS_DB:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    del USERS_DB[user_id]
    return None