from sqlalchemy.orm import declarative_base

# Creamos la clase Base de la que heredarán todos nuestros modelos
Base = declarative_base()

# Importamos los modelos para que Base los "conozca"
from .user import User
from .product import Product
from .alert import Alert