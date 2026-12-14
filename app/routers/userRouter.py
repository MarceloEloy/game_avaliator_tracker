from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.services.userService import UserService
from app.schemas import UserRequest, UserResponse
from app.models import User

router = APIRouter(prefix="/users", tags=["users"])

def get_userService(db: AsyncSession = Depends(get_db)) -> UserService:
    return UserService(db)

@router.post("/")
async def create_user(dto: UserRequest, service: UserService = Depends(get_userService)) -> UserResponse:

     return await service.add_user(dto)
