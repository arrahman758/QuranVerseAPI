# we are making old python virtual environment by venv
from fastapi import FastAPI, Path
from typing import Optional

app = FastAPI(title="This is env virtual environment")

@app.get("/{item_id}")
def get_data(
    item_id: int = Path(..., gt=0),       # path parameter with validation
    q: Optional[str] = None               # single optional string query parameter
):
    return {
        "message": "item_id fetch successfully",
        "item_id": item_id,
        "q_param": q
    }

