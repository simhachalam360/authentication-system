from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.users.schemas.user import UserCreate, UserResponse
from app.users.services.user_service import create_user_service, get_all_users_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/",response_model=UserResponse)
def create_user(user:UserCreate,db:Session=Depends(get_db)):
    return create_user_service(db,user)

@router.get("/",response_model=list[UserResponse])
def get_users(db:Session=Depends(get_db)):
    return get_all_users_service(db)