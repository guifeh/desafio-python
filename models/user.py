from sqlmodel import Field, SQLModel


class Users(SQLModel, table = True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str