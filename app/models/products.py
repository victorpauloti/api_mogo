# field responsavel criar um alias da variavies
# configdict configuracoes internas do pydantic para nosso modelo

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from bson import ObjectId


class Products(BaseModel):
    id: Optional[ObjectId] = Field(None, alias='_id')
    name: str
    price: float
    description: Optional[str] = None
    stock: int