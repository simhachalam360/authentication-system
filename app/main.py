from fastapi import FastAPI
from app.database.connection import Base,engine
from app.users.models.user import User
from app.users.routes.user import router as user_router
from app.users.routes.auth import router as auth_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Fastapi",description="Anthentication and authorization project"
)

app.include_router(user_router)
app.include_router(auth_router)
@app.get("/")
def index():
    return{"msg":'welcome to fastapi'}
