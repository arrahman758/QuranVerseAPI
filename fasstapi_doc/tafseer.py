
import requests
from fastapi import FastAPI

app = FastAPI()

TAFSEER_URL = "https://api.alquran.cloud/v1/tafseer"

@app.get("/tafseer/{tafseer_id}/{surah}/{ayah}")
def get_tafseer(tafseer_id: int, surah: int, ayah: int):
    url = f"{TAFSEER_URL}/{tafseer_id}/{surah}/{ayah}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Tafseer not found"}
