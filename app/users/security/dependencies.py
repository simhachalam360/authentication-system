from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError,jwt
from sqlalchemy.orm import Session

from app.config.settings import settings
from app.database.connection import get_db

from app.users.models.user import User
from app.users.repositeries.user_repository import get_user_by_email

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token:str = Depends(oauth2_scheme),db:Session=Depends(get_db))->User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authentication":"Bearer"}
    )
    try:
        #decode JWT
        payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])

        #get user information from jwt
        user_id = payload.get("user_id")
        email = payload.get("email")

        if user_id is None or email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    #Find user in Database
    user = get_user_by_email(db,email)

    if user is None:
        raise credentials_exception

    #user id checking
    if user.user_id != user_id:
        raise credentials_exception

    return user