from fastapi import FastAPI
from app.routers import userRouter

app = FastAPI()
app.include_router(userRouter.router)