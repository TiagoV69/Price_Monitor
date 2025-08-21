from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import dependencies
from app.crud import crud_product
from app.schemas import product as product_schema

router = APIRouter()

@router.post("/", response_model=product_schema.Product)
def create_product(
    *,
    db: Session = Depends(dependencies.get_db),
    product_in: product_schema.ProductCreate
):
    """
    Registra un nuevo producto en el sistema a partir de una URL.
    Si el producto ya existe, devuelve el producto existente.
    """
    # 1. Comprobar si ya existe un producto con esa URL
    # Convertimos la URL de Pydantic a un string para la búsqueda
    url_str = str(product_in.url)
    existing_product = crud_product.get_product_by_url(db=db, url=url_str)
    
    if existing_product:
        # Si ya existe, simplemente lo devolvemos
        return existing_product
    
    # 2. Si no existe, lo creamos
    new_product = crud_product.create_product(db=db, product=product_in)
    
    return new_product