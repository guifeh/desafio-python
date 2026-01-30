from typing import Union

from models.product import Product


class ProductUpdate(Product):
    name: str | None = None
    is_offer: Union[bool, None] = None
    price: str | None = None