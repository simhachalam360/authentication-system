from sqlalchemy.orm import Session

from app.users.schemas.auth import SignupRequest, LoginRequest
from app.users.schemas.user import UserCreate
from app.users.schemas.token import TokenResponse

from app.users.repositeries.user_repository import (
    get_user_by_email,
    create_user
)

from app.users.security.password import (
    hash_password,
    verify_password
)

from app.users.security.jwt import Create_access_token


def signup_user(db: Session, user_data: SignupRequest):

    existingUser = get_user_by_email(db, user_data.email)

    if existingUser:
        raise ValueError("email Already Existed")

    hashed_password = hash_password(user_data.password)

    user = create_user(
        db=db,
        user=UserCreate(
            name=user_data.name,
            email=user_data.email,
            password=hashed_password
        )
    )

    return user


def login_user(db: Session, login_data: LoginRequest) -> TokenResponse:

    user = get_user_by_email(db, login_data.email)

    if not user:
        raise ValueError("Invalid Email and password")

    password_valid = verify_password(
        login_data.password,
        user.password
    )

    if not password_valid:
        raise ValueError("Invalid Email and password")

    token_data = {
        "user_id": user.id,
        "email": user.email
    }

    access_token = Create_access_token(token_data)

    return TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )