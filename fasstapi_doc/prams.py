from fastapi import FastAPI

app = FastAPI()

fake_items = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    return fake_items[skip : skip + limit] #slicing ka use kai he 

from fastapi import FastAPI

app = FastAPI()

@app.get("/query/{item_id}")
async def optional_params(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}

# Query parameter type conversion

'''from fastapi import FastAPI
app= FastAPI()
 
@app.get('/items/{item_id}')
async  def read_items(item_id : str,q :str |None =None , short : bool= False):
     item = {'item_id':item_id}
     if q:
         item.update({'q':q})
     if not short :
         item.update({'description ': 'this is amazing item that has long discription '})
     return item'''
     
     
# maltiple path parameter paractice
'''from fastapi import FastAPI

app = FastAPI()

@app.get('/users/{user_id}/items/{item_id}')
async def read_items(item_id: int, user_id: int, q: str | None = None, short: bool = False):
    item = {
        'item_id': item_id,
        'owner_id': user_id
    }

    if q:
        item.update({"q": q})

    if not short:
        item.update({'description': 'this is an amazing item that has a long description'})

    return item

   # Required Query Prameter 
@app.get ('/root/{item_id}')
async def Required_params(item_id : int ,  need: str):
    item = {'item_id': item_id,'required':need} 
    return item'''