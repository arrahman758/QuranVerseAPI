from fastapi import FastAPI
app = FastAPI()

@app.get('/')
def home():
    return { 'Name':'Ata Ur Rehman '}

@app.get('/items/{item_id}')
def get_item (item_id: int):
    return {'message':item_id}

@app.get('/items/')
def query_params(q: str|None = None):
    return {'message':q}