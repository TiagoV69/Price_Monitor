from pydantic import BaseModel
from .user import User  # Importamos para anidar la informacion
from .product import Product # Importamos para anidar la informacion

#    Esqueema Base
class AlertBase(BaseModel):
    desired_price: float

#    Esquema para la Creacion
# Para crear una alerta, necesitamos saber a qué usuario pertenece (owner_id)
# y para que producto es (product_id).
class AlertCreate(AlertBase):
    owner_id: int
    product_id: int

#     esquema para la lectura a devolver por la API 
# cuando devolvamos una alerta, queremos mostrar la informacion completa
# no solo los IDs Por eso anidamos los schemas de User y Product.
class Alert(AlertBase):
    id: int
    is_active: bool
    owner: User
    product: Product

    class Config:
        from_attributes = True