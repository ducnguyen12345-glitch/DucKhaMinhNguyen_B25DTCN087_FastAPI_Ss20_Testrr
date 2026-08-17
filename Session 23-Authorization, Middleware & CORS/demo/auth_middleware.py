from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import cast

from database import get_db
from security import decode_access_token
from services.auth import get_user_by_username
from models.user import UserModel

security = HTTPBearer()

# Đứng giữa API và DB
def get_current_user(
        cred: HTTPAuthorizationCredentials = Depends(security),
        db: Session = Depends(get_db)
    ):
    token = cred.credentials
    payload = decode_access_token(token)

    if not payload or not payload.get('username'):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Token ko hợp lệ hoặc đã hết hạn')

    user_db = get_user_by_username(payload['username'], db)
    if not user_db:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Không tìm thấy người dùng')

    return user_db

def get_current_admin(current_admin: UserModel = Depends(get_current_user)):
    if cast(str,current_admin.role) != 'admin':
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Không có quyền admin')
    return current_admin