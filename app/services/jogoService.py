from fastapi import Depends, HTTPException, status
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.schemas import JogoRequest, JogoResponse
from app.models import Jogo, Gameplay

class JogoService:
    def __init__(self, db: AsyncSession):
        self.db = db

    def cehck_jogo_exists(self, id: int):
        if self.db.get(Jogo, id) is None:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detail= "jogo com id: {id} não encontrado."
            )

    async def check_nota_atualizada(self, id: int):
        jogo: Jogo = await self.db.get(Jogo, id)

        stmt = select(func.sum(Gameplay.nota_jogo)/func.count(Gameplay.nota_jogo)).where(Gameplay.jogo_id == id)
        result = await self.db.scalar(stmt)

        if result != jogo.nota:
            jogo.nota = result
            await self.db.commit()
            await self.db.refresh(jogo)

    async def add_jogo(self, dto: JogoRequest) -> Jogo:
        jogo: Jogo = Jogo(
            nome = dto.nome,
            resenha = dto.resenha,
            desenvolvedor = dto.desenvolvedor,
            duracao = dto.duracao
        )
        self.db.add(jogo)
        await self.db.commit()
        await self.db.refresh(jogo)
        return jogo