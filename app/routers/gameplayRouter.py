from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.gameplayService import GameplayService
from app.models import Gameplay
from app.schemas import GameplayRequest, GameplayResponse
from app.database import get_db

router = APIRouter(prefix="/gameplay", tags=["Gameplay"])

async def get_gameplayService(db: AsyncSession = Depends(get_db)):
    return GameplayService(db=db)

@router.post(path="/")
async def add_gameplay(dto: GameplayRequest, service: GameplayService = Depends(get_gameplayService)) -> GameplayResponse:
    return await service.add_gameplay(dto=dto)