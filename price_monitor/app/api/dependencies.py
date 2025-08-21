from app.core.database import SessionLocal

def get_db():
    """
    Funcion de dependencia que crea y cierra una sesion en la base de datoss
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()