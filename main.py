from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
import requests

app = FastAPI()
BASE_URL = "http://api.alquran.cloud/v1" 
TEXT_EDITION = "quran-uthmani" 

templates = Jinja2Templates(directory="templates")

@app.get("/view/surah/{surah_number}")
def get_surah(request: Request, surah_number: int):
    url = f"{BASE_URL}/surah/{surah_number}/{TEXT_EDITION}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        target_surah = data.get("data")
        
        if target_surah:
            return templates.TemplateResponse(
                "index.html",
                {
                    "request": request,
                    "surah_name_english": target_surah.get("englishName"),
                    "surah_name_arabic": target_surah.get("name"),
                    "ayahs": target_surah.get("ayahs", [])
                }
            )

    return {"error": f"Surah {surah_number} not found"}

@app.get("/surah/{surah_number}/ayah/{ayah_number}")
def get_ayah(request: Request, surah_number: int, ayah_number: int):
    url = f"{BASE_URL}/ayah/{surah_number}:{ayah_number}/{TEXT_EDITION}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        ayah_data = data.get("data")
        
        if ayah_data:
            return templates.TemplateResponse(
                "index.html",
                {
                    "request": request,
                    "surah_name_english": ayah_data.get("surah", {}).get("englishName", f"Surah {surah_number}"),
                    "surah_name_arabic": ayah_data.get("surah", {}).get("name", f"سورة {surah_number}"),
                    "ayahs": [
                        {
                            "number": ayah_data.get("numberInSurah", ayah_number), 
                            "text": ayah_data.get("text", "Ayah text not found") 
                        }
                    ]
                }
            )

    return {"error": f"Ayah {ayah_number} in Surah {surah_number} not found"}