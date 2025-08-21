from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from .base import Base  # Importaremos Base más adelante

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    is_active = Column(Boolean, default=True)

    # Relacion: Un usuario puede tener muchas alertas
    alerts = relationship("Alert", back_populates="owner")