import enum
from datetime import datetime
import uuid
from sqlalchemy import DateTime, Enum as SAEnum, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Status(str, enum.Enum):
    EM_ANDAMENTO = "em_andamento"
    ZERADO = "zerado"
    PLATINADO = "platinado"


class User(Base):
    __tablename__ = "usuarios"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String, nullable=False)
    jogo_favorito: Mapped[str] = mapped_column(String)
    platinas: Mapped[int] = mapped_column(Integer, default=0)
    tempo_de_gameplay: Mapped[float] = mapped_column(Float, default=0.0)

    user_gameplays: Mapped[list["Gameplay"]] = relationship(back_populates="jogador")


class Jogo(Base):
    __tablename__ = "jogos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String)
    nota: Mapped[int] = mapped_column(Integer)
    resenha: Mapped[str] = mapped_column(String)
    desenvolvedor: Mapped[str] = mapped_column(String)
    duracao: Mapped[float] = mapped_column(Float)

    jogo_gameplays: Mapped[list["Gameplay"]] = relationship(back_populates="jogo")


class Gameplay(Base):
    __tablename__ = "gameplays"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    jogador_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("usuarios.id"))
    jogo_id: Mapped[int] = mapped_column(ForeignKey("jogos.id"))
    nota_jogo: Mapped[int] = mapped_column(Integer)
    status: Mapped[Status] = mapped_column(
            SAEnum(Status, name="status"),
            default=Status.EM_ANDAMENTO
        )
    data_inicio: Mapped[datetime] = mapped_column(DateTime)
    data_zerado: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    data_platinado: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    jogo: Mapped["Jogo"] = relationship(back_populates="jogo_gameplays")
    jogador: Mapped["User"] = relationship(back_populates="user_gameplays")