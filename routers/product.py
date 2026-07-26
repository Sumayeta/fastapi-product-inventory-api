from fastapi import APIRouter, Depends
from dependencies import get_db
from crud import create_product, update_product, delete_product, get_all_products, get_product_by_id
from schemas import ProductCreate, ProductUpdate, ProductResponse
from sqlalchemy.orm import Session

router = APIRouter(prefix="/products", tags=["Products"])

from typing import List

@router.get("/products", response_model=List[ProductResponse])
def get_all_products_route(db: Session = Depends(get_db)):
    return get_all_products(db)

@router.get("/{id}", response_model=ProductResponse)
def get_product(id: int, db: Session = Depends(get_db)):
    return get_product_by_id(db, id)

@router.post("/", response_model=ProductResponse)
def create_new_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product(db, product)

@router.put("/{id}", response_model=ProductResponse)
def update_existing_product(
    id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    return update_product(db, id, product)


@router.delete("/{id}", response_model=ProductResponse)
def delete_existing_product(
    id: int,
    db: Session = Depends(get_db)
):
    return delete_product(db, id)