from sqlalchemy import Column, Integer, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .base import Base # para un futuro

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    desired_price = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)
    
    # Claves foraneas para las relaciones
    owner_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    # Relacion: Una alerta pertenece a un usuario (owner) y a un producto
    owner = relationship("User", back_populates="alerts")
    product = relationship("Product", back_populates="alerts")