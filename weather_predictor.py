import requests
from sklearn.tree import DecisionTreeClassifier

weather_data = [[30, 25], [28, 35], [25, 45], [32, 30],
                [22, 85], [19, 92], [20, 80], [18, 95]]
rain_results = [0, 0, 0, 0, 1, 1, 1, 1]

model = DecisionTreeClassifier(random_state=42)
model.fit(weather_data, rain_results)

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": -26.19,
    "longitude": 28.32,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone": "auto",
}

response = requests.get(url, params=params, timeout=10)
response.raise_for_status()
current = response.json()["current"]

temp = current["temperature_2m"]
humidity = current["relative_humidity_2m"]
wind = current["wind_speed_10m"]

prediction = model.predict([[temp, humidity]])[0]
print(f"Live temperature: {temp}")
print(f"Live humidity: {humidity}%")
print(f"Live wind: {wind} km/h")
if prediction == 1:
    print("Prediction: Bring an umbrella (rain likely)")
else:
    print("Prediction: Clear skies, no rain")
