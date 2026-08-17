from pydantic import BaseModel
from typing import Optional

class UserRegisterRequest(BaseModel):
    username: str
    password: str
    role: Optional[str] = 'student'

class UserLoginRequest(BaseModel):
    username: str
    password: str
        