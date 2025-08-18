from fastapi import FastAPI

#    Creamos una instancia de la aplicacion FastAPI
#    Esta instancia sera el punto principal de interaccion para crear toda la API.
app = FastAPI(title="Price Monitor API",
              description="API para el monitoreo de precios de productos.",
              version= "0.1.0")

# Definir un endpoint para la ruta raíz ("/")
# El decorador @app.get("/") le dice a FastAPI que esta función
# manejará las peticiones GET a la URL raíz.
@app.get("/")
def read_root():
    """
    Endpoint raíz de la API. Devuelve un saludo de bienvenida.
    """
    return {"message": "Welcome to the Price Monitoring Alert System!"}