
from typing import Union
from sqlmodel import Field, SQLModel


class Product(SQLModel, table = True):
    id: int | None = Field(default = None, primary_key=True)
    name: str
    is_offer: Union[bool, None] = None
    price: str
