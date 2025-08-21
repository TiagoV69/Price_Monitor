from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base # lo mismo que en "user, alert y base" lo dejaremos para un futuro

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String(2048), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=True)
    current_price = Column(Float, nullable=True)
    last_checked = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relacion: Un producto puede estar en muchas alertas
    alerts = relationship("Alert", back_populates="product")