from sqlmodel import Session, select

from models.user import Users


def get_user_by_email(session: Session, email: str) -> Users | None:
    return session.exec(select(Users).where(Users.email == email)).first()
