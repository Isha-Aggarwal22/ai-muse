from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from database.dependencies import get_db
from services.auth_service import login_user
from core.security import get_current_user
from models.user import User

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    response = login_user(
        request.email,
        request.password,
        db,
    )

    if response is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    return response

@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": current_user.id,
        "name": current_user.full_name,
        "email": current_user.email,
    }