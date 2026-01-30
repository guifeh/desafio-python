
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select

from core.database import get_session
from dependencies.auth import get_current_user
from models.product import Product
from models.user import Users
from schemas.product import ProductUpdate

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/")
def create_product(product: Product, current_user: Users = Depends(get_current_user),session: Session = Depends(get_session)) -> Product:
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

@router.get("/")
def get_products(
    current_user: Users = Depends(get_current_user),
    session: Session = Depends(get_session),
    offset: int = 0,
    limit: Annotated[int, Query(le=100,)] = 100,
) -> list[Product]:
    products = session.exec(select(Product).offset(offset).limit(limit)).all()
    return products

@router.get("/{product_id}")
def get_product(
    product_id: int,
    session: Session = Depends(get_session),
    current_user: Users = Depends(get_current_user),
) -> Product:
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404,detail="Product not found")
    return product

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    current_user: Users = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404,detail="Product not found")
    session.delete(product)
    session.commit()
    return HTTPException(status_code=204,detail="Product deleted successfully")

@router.patch("/{product_id}")
def update_product(
    product_id: int, 
    product: ProductUpdate, 
    current_user: Users = Depends(get_current_user), 
    session: Session = Depends(get_session)
    ) -> Product:
    product_db = session.get(Product, product_id)
    if not product_db:
        raise HTTPException(status_code=404,detail="Product not found")
    product_data = product.model_dump(exclude_unset=True)
    product_db.sqlmodel_update(product_data)
    session.add(product_db)
    session.commit()
    session.refresh(product_db)
    return product_db