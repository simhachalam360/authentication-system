from sqlalchemy.orm import Session

from app.users.repositeries.user_repository import create_user, get_all_users
from app.users.schemas.user import UserCreate

def create_user_service(db: Session,user: UserCreate):
    return create_user(db,user)

def get_all_users_service(db:Session):
    return get_all_users(db)