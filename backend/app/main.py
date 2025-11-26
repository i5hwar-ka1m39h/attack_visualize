from fastapi import FastAPI
from typing import Union
app = FastAPI()

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
DATABASE_URL = ""

engine = create_async_engine(DATABASE_URL, echo=True)



AsyncSessionLocal = sessionmaker(
    engine , class_=AsyncSession, expire_on_commit=False # type:ignore
)

async def get_db():
    async with AsyncSessionLocal() as session: #type:ignore
        yield session





@app.get("/")
def main_entry():
    return {"message":"you have tried to access root."}

@app.get("/user/{user_id}")
def user_get(user_id:str, q:Union[str, None]=None):
    return{"user_id":user_id, "q":q}
