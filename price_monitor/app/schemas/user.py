from pydantic import BaseModel, EmailStr

# La Base contiene los campos comunes que se pueden compartir
class UserBase(BaseModel):
    email: EmailStr # Valida que el string sea un formato de email valido

# --- ESquema pa la creacion ---
# Hereda de UserBase. Se usa cuando se crea un nuevo usuario
class UserCreate(UserBase):
    pass # Por ahora, no tiene campos adicionales

# --- Esquema para la lectura ---
# Este es el schema que se devolvera al cliente
# No queremos devolver nunca la contraseña, por ejemplo
class User(UserBase):
    id: int
    is_active: bool

    class Config:
        # Pydantic 5: from_attributes = True
        # Esto permite que el modelo Pydantic lea los datos
        # directamente desde un objeto de SQLAlchemy (nuestro modelo User)
        from_attributes = True