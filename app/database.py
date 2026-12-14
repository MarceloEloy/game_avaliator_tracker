from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

database_url = "postgresql+asyncpg://user:postgres@localhost:5555/games_db"

Base = declarative_base()

engine = create_async_engine(database_url, echo=True)

SessionLocal : AsyncSession = async_sessionmaker(bind = engine)

async def get_db():
    async with SessionLocal() as session:
        yield session

