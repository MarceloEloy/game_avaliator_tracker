from fastapi import APIRouter, Depends
from app.services.jogoService import JogoService
from app.schemas import JogoRequest, JogoResponse
from app.models import Jogo
from app.database import get_db, AsyncSession

router = APIRouter(prefix="/jogo", tags=["Jogo"])

async def get_jogoService(db: AsyncSession = Depends(get_db) ):
    return JogoService(db)

@router.post(path="/")
async def add_jogo(dto: JogoRequest, service: JogoService = Depends(get_jogoService)):
    return await service.add_jogo(dto)