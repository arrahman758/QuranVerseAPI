import requests
from fastapi import FastAPI

app = FastAPI()
BASE_URL = "https://quranapi.pages.dev/api"

#full surah 

@app.get("/surah/{surah_number}")
def get_surah(surah_number: int):
    url = f"{BASE_URL}/{surah_number}.json"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return {"error": "Surah not found"}

# for any ayah 

@app.get("/surah/{surah_number}/ayah/{ayah_number}")
def get_ayah(surah_number: int, ayah_number: int):
    url = f"{BASE_URL}/{surah_number}/{ayah_number}.json"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return {"error": "Ayah not found"}

