import uuid
from fastapi import Depends
from app.database import get_db, AsyncSession
from app.models import User
from app.schemas import UserRequest, UserResponse

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    def check_user_exists(self, user_id: uuid.UUID) -> bool:
        return self.db.get(User, user_id) is not None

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