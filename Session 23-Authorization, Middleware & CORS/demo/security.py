import bcrypt
import jwt
from datetime import datetime, timedelta, timezone

SECRET_KEY = 'fdsfdsff'
ALGORITHM = 'HS256'
EXPIRE_MINUTES = 60

def hashed_password(password: str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed_password):
    return bcrypt.checkpw(password.encode(), hashed_password.encode())

def create_acces_token(data: dict):
    payload = {**data, 'exp': datetime.now(timezone.utc) + timedelta(minutes=EXPIRE_MINUTES)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)
    except jwt.PyJWKError:
        return None
    