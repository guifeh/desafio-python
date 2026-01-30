from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from sqlmodel import Session

from core.config import ALGORITHM, SECRET_KEY
from core.database import get_session
from repositories.user_repository import get_user_by_email

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str =Depends(oauth2_scheme), sesion: Session=Depends(get_session)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401,detail="Token invalid")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401,detail="Token invalid")
    
    user = get_user_by_email(sesion,email)
    if user is None:
        raise HTTPException(status_code=404,detail="User not found")
    
    return user