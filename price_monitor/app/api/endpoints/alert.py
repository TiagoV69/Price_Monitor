from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api import dependencies

# Importamos todas las funciones CRUD que necesitaremos
from app.crud import crud_alert, crud_user, crud_product
from app.schemas import alert as alert_schema

router = APIRouter()

@router.post("/", response_model=alert_schema.Alert)
def create_alert(
    *,
    db: Session = Depends(dependencies.get_db),
    alert_in: alert_schema.AlertCreate
):
    """
    Crea una nueva alerta para un usuario sobre un producto especifico.
    """
    # Valido que el usuario (owner) existe
    user = crud_user.get_user(db, user_id=alert_in.owner_id)
    if not user:
        raise HTTPException(status_code=404, detail="El usuario especificado no existe.")

    # Valido que el producto si existe
    product = crud_product.get_product(db, product_id=alert_in.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="El producto especificado no existe.")
    
    # Si todo es valido creamos la alerta
    new_alert = crud_alert.create_alert(db=db, alert=alert_in)
    
    return new_alert