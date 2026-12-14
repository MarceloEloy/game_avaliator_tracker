import uuid

from pydantic import BaseModel
from app.models import Status

class UserRequest(BaseModel):
    nome: str
    jogo_favorito: str
    platinas: int
    tempo_de_gameplay: float

class UserResponse(BaseModel):
    id: uuid.UUID
    nome: str
    jogo_favorito: str
    platinas: int
    tempo_de_gameplay: float

class JogoRequest(BaseModel):
    nome: str
    nota: int
    status: Status
    resenha: str
    desenvolvedor: str
    duracao: float

class JogoResponse(BaseModel):
    id: int
    nome: str
    nota: int
    status: Status
    resenha: str
    desenvolvedor: str
    duracao: float

class GameplayRequest(BaseModel):
    jogador_id: str
    jogo_id: int
    data_inicio: str
    data_zerado: str
    data_platinado: str

class GameplayResponse(BaseModel):
    id: str
    jogador_id: str
    jogo_id: int
    data_inicio: str
    data_zerado: str
    data_platinado: str