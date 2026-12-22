from jose import jwt
from app.config.settings import settings

def Create_access_token(data:dict):
    token = jwt.encode(
        data,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM

    )

    return token