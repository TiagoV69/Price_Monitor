from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate

def get_user_by_email(db: Session, email: str):
    """
    Busca y devuelve un usuario por su email.s
    """
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user: UserCreate):
    """
    Crea un nuevo usuario en la base de datos
    """
    # Creamos un objeto del modelo SQLAlchemy a partir de los datos del schema
    db_user = User(email=user.email)
    
    # Añadimos el objeto a la sesion de la base de datos
    db.add(db_user)
    
    # Confirmamos los cambios para que se guarden en la base de datos
    db.commit()
    
    # Refrescamos la instancia para obtener los datos nuevos de la BD como el id
    db.refresh(db_user)
    
    return db_user