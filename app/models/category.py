from pydantic import BaseModel
from typing import Optional # definir tipos opcionais em atributos de classes

# modelo de dados para login e nao de usuario
class Category(BaseModel):
    id_category: int
    name_category: str
    description_caregory: Optional[str] = None