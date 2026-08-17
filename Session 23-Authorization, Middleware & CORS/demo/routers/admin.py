from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas.auth import UserRegisterRequest, UserLoginRequest
from services.auth import register_user, login_user
from database import get_db
from auth_middleware import get_current_user, get_current_admin
from models.user import UserModel

router = APIRouter(prefix='/admin', tags=['Admin'])

@round.get('/users')
def get_my_info(current_admin: UserModel = Depends(get_current_admin), db: Session = Depends(get_db)):
    return current_admin