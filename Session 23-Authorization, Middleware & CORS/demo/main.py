from fastapi import FastAPI

from database import Base, engine, get_db
from routers.auth import router as router_auth
from routers.user import router as router_user
from routers.admin import router as router_admin

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(router_auth)
app.include_router(router_admin)
