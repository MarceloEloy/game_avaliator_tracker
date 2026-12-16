import uuid
from fastapi import Depends, HTTPException, status
from sqlalchemy.exc import NoResultFound
from app.database import get_db, AsyncSession
from app.models import User
from app.schemas import UserRequest, UserResponse

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    def check_user_exists(self, id: uuid.UUID) -> bool:
         
         if self.db.get(User, id) is None:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detail= "jogador com id: {id} não encontrado."
            )

    # Function to set the total gameplay time of a user based on the game media durations
    def set_user_tempo_de_gameplay(self, user: User) -> User:

        tempo_total = 0.0

        for gameplay in user.user_gameplays:
            tempo_total += gameplay.jogo.duracao

        user.tempo_de_gameplay = tempo_total
        return user

    async def add_user(self, dto: UserRequest) -> User:
        user: User = User(
            nome = dto.nome,
            jogo_favorito = dto.jogo_favorito,
            platinas = dto.platinas
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user