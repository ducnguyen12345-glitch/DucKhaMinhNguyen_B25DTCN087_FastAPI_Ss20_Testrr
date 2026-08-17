from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas.auth import UserRegisterRequest, UserLoginRequest
from services.auth import register_user, login_user
from database import get_db
from auth_middleware import get_current_user
from models.user import UserModel

router = APIRouter(prefix='/user', tags=['User'])

@round.get('/me')
def get_my_info(current_user: UserModel = Depends(get_current_user)):
    return current_user