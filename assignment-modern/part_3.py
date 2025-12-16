from fastapi import FastAPI, Query, Cookie, Path
from pydantic import BaseModel

app = FastAPI(
    title="Assignment Part 3: Route Parameters Practice",
    description="Practicing Path, Query, Body, Header, and Cookie inputs."
)

# GET endpoint with path, query, cookie
@app.get('/part_3/item/{user_id}')
def get_data(
    user_id: int = Path(..., gt=0),
    username: str = Query(...),
    session_id: str | None = Cookie(default=None)
):
    return {
        "message": "Data fetched successfully",
        "user_id": user_id,
        "username": username,
        "session_id": session_id
    }

 #we will  set cookie so that's we are add cookie route 
from fastapi.responses import Response

@app.get("/set-cookie")
def set_cookie(response: Response):
    response.set_cookie(
        key="session_id",
        value="abc123"
    )
    return {"message": "Cookie saved in browser"}


# POST request assignment
class InfoUser(BaseModel):
    id: int
    name: str
    city: str

@app.post("/part3/post/{item_id}")
def post_item(
    item_id: int = Path(..., gt=0),  # Path parameter
    q: str | None = Query(default=None),  # Query parameter
    session_id: str | None = Cookie(default=None),  # Cookie
    user: InfoUser = ...  # Request body
):
    return {
        "item_id": item_id,
        "query_param": q,
        "session_cookie": session_id,
        "user_data": user.dict()  # Convert Pydantic model to dictionary
    }



    #PUT REQUEST ASSAIGNMENT 

class UpdateUser(BaseModel):
    name: str
    city: str

@app.put('/part3/put/{item_id}')
def put_items(
    item_id :int = Path(...,gt=0),
    q:str | None = Query(default=None),
    session_id:str | None = Cookie(default=None),
    userupdate: UpdateUser = ...
): 
    return {
        'message ': 'date updated successfully',
        'item_id': item_id,
        'query_param': q,
        'session_cookie': session_id,
        "updated_data": userupdate.dict()  
    }

# PATCH REQUEST ASSAIGNMENT
