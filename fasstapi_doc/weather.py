from fastapi import FastAPI 
import requests


API_KEY = "f15d971db13638989529532254fc3841"



app= FastAPI()

@app.get('/weather/{city}')
async def weather_route(city: str):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        
        #return data

        return {
            "city": city,
            "weather": data["weather"][0]["description"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"]
        }
    else:
        return {"error": response.status_code}
    
   




#30-days climate forecast API

# import requests
# from fastapi import FastAPI

# app = FastAPI()

# API_KEY = "f15d971db13638989529532254fc3841"

# @app.get("/climate")
# def climate(lat: float = 35, lon: float = 139):
#     url = f"https://pro.openweathermap.org/data/2.5/forecast/climate?lat={lat}&lon={lon}&appid={API_KEY}"
    
#     response = requests.get(url)
    
#     return response.json()
