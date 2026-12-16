import uuid, datetime

from pydantic import BaseModel
from app.models import Status

class UserRequest(BaseModel):
    nome: str
    jogo_favorito: str | None = None
    platinas: int | None = None
    tempo_de_gameplay: float | None = None

class UserResponse(BaseModel):
    id: uuid.UUID
    nome: str | None = None
    jogo_favorito: str | None = None
    platinas: int | None = None
    tempo_de_gameplay: float | None = None

class JogoRequest(BaseModel):
    nome: str
    nota: float | None = None
    resenha: str | None = None
    desenvolvedor: str | None = None
    duracao: int | None = None

class JogoResponse(BaseModel):
    id: int
    nome: str | None = None
    nota: int | None = None
    resenha: str | None = None
    desenvolvedor: str | None = None
    duracao: float | None = None

class GameplayRequest(BaseModel):
    jogador_id: uuid.UUID | None = None
    jogo_id: int | None = None
    nota_jogo: int | None = None
    status: Status | None = None
    data_inicio: str | None = None
    data_zerado: str | None = None
    data_platinado: str | None = None

class GameplayResponse(BaseModel):
    id: uuid.UUID
    jogador_id: uuid.UUID | None = None
    jogo_id: int | None = None
    nota_jogo: int | None = None
    status: Status | None = None
    data_inicio: datetime.datetime | None = None
    data_zerado: datetime.datetime | None = None
    data_platinado: datetime.datetime | None = None