import requests



api_key = "f15d971db13638989529532254fc3841"

city = "Lahore"

# API link
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"


response = requests.get(url)


if response.status_code == 200:
    data = response.json()
    print(data)
    
    weather = data["weather"][0]["id"]
    temperature = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    
    print("City:", city)
    print("Weather:", weather)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
else:
    print("Error:", response.status_code)



# try with function 

#import requests

# API_KEY = "f15d971db13638989529532254fc3841"

# def get_weather(city):
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
#     response = requests.get(url)

#     if response.status_code == 200:
#         data = response.json()

#         return {
#             "city": city,
#             "weather": data["weather"][0]["description"],
#             "temperature": data["main"]["temp"],
#             "humidity": data["main"]["humidity"]
#         }
#     else:
#         return {"error": "City not found"}
