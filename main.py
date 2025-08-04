from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from models import User, Token
from auth import get_current_active_user, login_for_access_token, register_user

app = FastAPI()

@app.post("/register")
async def register(username: str, password: str, email: str | None = None):
    return await register_user(username, password, email)

@app.post("/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    return await login_for_access_token(form_data)

@app.get("/users/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    return current_user