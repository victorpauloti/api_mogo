from pydantic import BaseModel

# modelo de dados para login e nao de usuario
class LoginPayload(BaseModel):
    username: str
    password: str