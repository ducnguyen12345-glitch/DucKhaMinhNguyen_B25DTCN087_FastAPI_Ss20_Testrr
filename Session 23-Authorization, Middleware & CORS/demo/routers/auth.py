from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas.auth import UserRegisterRequest, UserLoginRequest
from services.auth import register_user, login_user
from database import get_db

router = APIRouter(prefix='/auth', tags=['Authentication'])

@router.post('/')
def register(user: UserRegisterRequest, db: Session = Depends(get_db)):
    return register_user(user, db)


@router.post('/')
def login(user: UserLoginRequest, db: Session = Depends(get_db)):
    return login_user(user, db)