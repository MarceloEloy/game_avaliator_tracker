from fastapi import FastAPI
from app.routers import userRouter, jogoRouter, gameplayRouter

app = FastAPI()
app.include_router(userRouter.router)
app.include_router(jogoRouter.router)
app.include_router(gameplayRouter.router)