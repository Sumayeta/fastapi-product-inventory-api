from sqlalchemy.orm import Session

from database_models import Products
from schemas import ProductCreate, ProductUpdate


def get_all_products(db: Session):
    return db.query(Products).all()


def get_product_by_id(db: Session, id: int):
    return db.query(Products).filter(Products.id == id).first()


def create_product(db: Session, product: ProductCreate):
    db_product = Products(
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity,
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


def update_product(db: Session, id: int, product: ProductUpdate):
    db_product = db.query(Products).filter(Products.id == id).first()

    if db_product is None:
        return None

    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity

    db.commit()
    db.refresh(db_product)

    return db_product


def delete_product(db: Session, id: int):
    db_product = db.query(Products).filter(Products.id == id).first()

    if db_product is None:
        return None

    db.delete(db_product)
    db.commit()

    return db_product