from fastapi import FastAPI
from app.routers import userRouter, jogoRouter

app = FastAPI()
app.include_router(userRouter.router)
app.include_router(jogoRouter.router)