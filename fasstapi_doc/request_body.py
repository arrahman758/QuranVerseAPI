from fastapi import FastAPI
from pydantic import BaseModel

class UserInfo(BaseModel):
    username: str
    age: int
    city: str

app = FastAPI()

@app.post("/info")
async def user_info(user_id: int, data: UserInfo):
    return {"user_id": user_id, **data.dict()}

@app.post("/test")
async def user_info(user_id: int, data: UserInfo,q:str |None = None):
    
    result = {"user_id": user_id, **data.dict()}
    if q :
        result.update({'q':q})
    return result


