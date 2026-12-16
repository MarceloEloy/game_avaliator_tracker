import datetime, uuid
from fastapi import Depends, HTTPException, status
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import Gameplay
from app.services import userService, jogoService
from app.schemas import GameplayRequest, GameplayResponse

class GameplayService():
    def __init__(self, db: AsyncSession):
        self.db = db;
        self.userService = userService.UserService(db=db);
        self.jogoservice = jogoService.JogoService(db=db);
        pass;

    async def set_data_inicio(self, gameplay: Gameplay):
        gameplay.data_inicio = datetime.datetime.now();
        return gameplay;

    async def add_gameplay(self, dto: GameplayRequest) -> GameplayResponse:

        self.userService.check_user_exists(dto.jogador_id);

        self.jogoservice.cehck_jogo_exists(dto.jogo_id);
        
        gameplay: Gameplay = Gameplay(
            jogador_id = dto.jogador_id,
            jogo_id = dto.jogo_id,
            status = dto.status,
            nota_jogo = dto.nota_jogo
        )
        gameplay = await self.set_data_inicio(gameplay);

        self.db.add(gameplay);
        await self.db.commit();
        await self.db.refresh(gameplay);
        return GameplayResponse(
            id = gameplay.id,
            nota_jogo= gameplay.nota_jogo,
            status= gameplay.status,
            jogador_id= gameplay.jogador_id,
            jogo_id= gameplay.jogo_id,
            data_inicio= gameplay.data_inicio

        );