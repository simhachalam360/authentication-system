from fastapi import APIRouter, Depends,HTTPException,status
from sqlalchemy.orm import session

from app.database.connection import get_db
from app.users.schemas.auth import SignupRequest, LoginRequest
from app.users.schemas.token import TokenResponse
from app.users.schemas.user import UserResponse
from app.users.services.auth_service import signup_user,login_user

router = APIRouter(prefix="/auth",tags=["Authentication"])
@router.post(
    "/signup",
    status_code=status.HTTP_201_CREATED,
    response_model=UserResponse
)
def signup(user_data:SignupRequest,db:session=Depends(get_db)):
    try:
        return signup_user(db,user_data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/login",response_model=TokenResponse)
def login(login_data:LoginRequest,db:session=Depends(get_db)):
    try:
        return login_user(db,login_data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=str(e))