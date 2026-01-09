from fastapi import FastAPI
from app.api.wishes import router as wishes_router
from app.db.database import engine, Base
from app.models.wish import Wish


app = FastAPI()

app.include_router(wishes_router, prefix="/wishes", tags=["Wishes"])


@app.get("/")
def root():
    return {"message": "hello world"}
