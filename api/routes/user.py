from datetime import timedelta
from fastapi import APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session

from core.security import create_access_token, get_password_hash, verify_password
from repositories.user_repository import get_user_by_email
from schemas.user import UserCreate, UserUpdate

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select

from core.database import get_session
from dependencies.auth import get_current_user
from models.user import Users

router = APIRouter(prefix="/user", tags=["Users"])

@router.post("/", status_code=201)
def create_users(user: UserCreate, session: Session = Depends(get_session)):
    exists = session.exec(select(Users.email == user.email)).first()
    if exists:
        return HTTPException(status_code=400,detail="user already exists")
    db_user = Users(
        email=user.email,
        hashed_password=get_password_hash(user.password)
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)    
    return {"id":db_user.id, "email":db_user.email }


@router.post("/")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session),
):
    user = get_user_by_email(session, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(
        data={"sub": user.email},
        expires_delta=timedelta(minutes=30),
    )
    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.delete("/{user_id}")
def delete_user(user_id: int,current_user: Users = Depends(get_current_user), session: Session = Depends(get_session)):
    user = session.get(Users,user_id)
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    session.delete(user)
    session.commit()
    return HTTPException(status_code=204,detail="User deleted successfully")

@router.patch("/{user_id}")
def update_user(user_id: int,user:UserUpdate,current_user: Users = Depends(get_current_user), session: Session = Depends(get_session)) -> Users:
    user_db = session.get(Users, user_id)
    if not user_db:
        raise HTTPException(status_code=404,detail="User not found")
    user_data = user.model_dump(exclude_unset=True)
    user_db.sqlmodel_update(user_data)
    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    return user_db