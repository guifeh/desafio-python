from datetime import datetime, timedelta, timezone
from typing import Annotated, Union

from fastapi import Depends, FastAPI, HTTPException, Query
import jwt
from pydantic import BaseModel
from sqlmodel import Field, Session, SQLModel, create_engine, select
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlmodel import select
from pwdlib import PasswordHash

from api.routes import products, user
from core.database import create_db_and_tables

app = FastAPI()

app.include_router(user.router)
app.include_router(products.router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
