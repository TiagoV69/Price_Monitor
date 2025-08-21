from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate

def get_product_by_url(db: Session, url: str):
    """
    Busca y devuelve un producto por su URL.
    """
    return db.query(Product).filter(Product.url == url).first()

def create_product(db: Session, product: ProductCreate):
    """
    Crea un nuevo producto en la base de datos.
    """
    db_product = Product(url=str(product.url)) # Convertimos HttpUrl a string
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product