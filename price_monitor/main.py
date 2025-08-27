from fastapi import FastAPI
from app.core.database import create_db_and_tables
from app.api.endpoints import user, product, alert

# Llama a la función para crear las tablas al iniciar la aplicación
create_db_and_tables()

#    Creamos una instancia de la aplicacion FastAPI
#    Esta instancia sera el punto principal de interaccion para crear toda la API.
app = FastAPI(title="Price Monitor API",
              description="API para el monitoreo de precios de productos.",
              version= "0.1.0")

# OJOO NO OLVIDAR incluir el router en la aplicacion principal
# Le decimos que todos los endpoints en este router deben empezar con /users
# y los etiquetamos como "Users" en la documentacion.
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(product.router, prefix="/products", tags=["Products"])
app.include_router(alert.router, prefix="/alerts", tags=["Alerts"])

# Definir un endpoint para la ruta raíz ("/")
# El decorador @app.get("/") le dice a FastAPI que esta función
# manejará las peticiones GET a la URL raíz.
@app.get("/")
def read_root():
    """
    Endpoint raíz de la API. Devuelve un saludo de bienvenida.
    """
    return {"message": "Welcome to the Price Monitoring Alert System!"}