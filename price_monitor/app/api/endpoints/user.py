from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import dependencies
from app.crud import crud_user
from app.schemas import user as user_schema

# APIRouter nos permite organizar nuestros endpoints en llamemoslo "mini-aplicaciones"
router = APIRouter()

@router.post("/", response_model=user_schema.User)
def create_user(
    *,
    db: Session = Depends(dependencies.get_db),
    user_in: user_schema.UserCreate
):
    """
    Crea un nuevo usuario en el sistema
    """
    # primero comprueba si ya existe un usuario con ese email
    existing_user = crud_user.get_user_by_email(db=db, email=user_in.email)
    if existing_user:
        # Si existe, sale error HTTP 400
        raise HTTPException(
            status_code=400,
            detail="Ya existe un usuario con este email.",
        )
    
    # segundo si no existe, lo creamos llamando a nuestra funcion CRUD
    new_user = crud_user.create_user(db=db, user=user_in)
    
    return new_user