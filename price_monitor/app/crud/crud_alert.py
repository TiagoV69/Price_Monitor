from sqlalchemy.orm import Session
from app.models.alert import Alert
from app.schemas.alert import AlertCreate

def create_alert(db: Session, alert: AlertCreate):
    """
    Crea una nueva alerta en la base de datos.
    """
    db_alert = Alert(
        desired_price=alert.desired_price,
        owner_id=alert.owner_id,
        product_id=alert.product_id
    )
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert

def get_user_alerts(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    """
    Obtiene todas las alertas de un usuario especifico.
    """
    return db.query(Alert).filter(Alert.owner_id == user_id).offset(skip).limit(limit).all()