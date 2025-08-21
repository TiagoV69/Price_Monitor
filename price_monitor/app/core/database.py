from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.base import Base # Importamos la Base de nuestros modelos

# --- CADENA DE CONEXION ---
# Formato para SQL Server con pyodbc:
# "mssql+pyodbc://<USUARIO>:<CONTRASEÑA>@<NOMBRE_SERVIDOR>/<NOMBRE_BD>?driver=ODBC+Driver+17+for+SQL+Server"

DB_USER = "monitor_precios_user"
DB_PASSWORD = "Monitoreo_precios321123"
DB_SERVER_NAME = "SANTIAGO-VARELA\\SQLEXPRESS" 
DB_NAME = "PriceMonitorDB"

# Construimos la URL de conexion
# La doble barra invertida \\ es necesaria para escapar el caracter en Python.
SQLALCHEMY_DATABASE_URL = (
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_SERVER_NAME}/{DB_NAME}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
)

# Creamos el motor de SQLAlchemy
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Creamos una fabrica de sesiones que usaremos para comunicarnos con la BD
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Funcion para crear las tablas en la base de datos
def create_db_and_tables():
    # Base.metadata.create_all() crea las tablas definidas en nuestros modelos
    # si no existen en la base de datos.
    Base.metadata.create_all(bind=engine)