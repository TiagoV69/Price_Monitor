from pydantic import BaseModel, HttpUrl
from datetime import datetime

#     Schema Base 
# Campos que son compartidos. Usamos HttpUrl para validar que la URL es válida.
class ProductBase(BaseModel):
    url: HttpUrl

#     Schema para la Creación 
# Este es el único dato que el usuario necesita enviar para crear un producto.
class ProductCreate(ProductBase):
    pass

#     Schema para la Lectura a devolver por la API
class Product(ProductBase):
    id: int
    name: str | None = None  # El nombre puede ser None al principio
    current_price: float | None = None # El precio puede ser None al principio
    last_checked: datetime

    class Config:
        from_attributes = True