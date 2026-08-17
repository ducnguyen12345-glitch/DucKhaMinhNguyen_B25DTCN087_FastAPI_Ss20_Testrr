from sqlalchemy.orm import Session
from schemas.auth import UserRegisterRequest, UserLoginRequest
from models.user import UserModel
from fastapi import HTTPException,status
from security import hashed_password, verify_password, create_acces_token, decode_access_token

def get_user_by_username(username: str, db: Session):
    return db.query(UserModel).filter(UserModel.username == username).first()

def register_user(user: UserRegisterRequest, db: Session):
    user_db = get_user_by_username(user.username, db)
    if user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Tên trùng')

    hashed_pw = hashed_password(user.password)
    new_user = UserModel(
        username = user.username,
        hashed_password = hashed_pw,
        role = user.role
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(user: UserLoginRequest, db: Session):
    user_db = get_user_by_username(user.username, db)
    if not user_db or not verify_password(user.password, user_db.hashed_password):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Thông tin đăng nhập không hợp lệ!')

    return{
        'access_token': create_acces_token({'username': user_db.username, 'role': user_db.role}),
        'token_type': 'bearer'
    }