import requests
import datetime
import json
with open("APP_ID","r") as f:
    APP_ID = f.readline().strip()
with open("API_KEY","r") as f:
    API_KEY = f.readline().strip()


'''Character limit: Maximum 50 characters

Supported activities:

Running/Jogging - "ran for 30 minutes", "jogged 2 miles"
Swimming - "swam for 1 hour", "swimming laps"
Walking - "walked 3 miles", "brisk walk 45 min"
Cycling - "biked for 1 hour", "rode bike 10 miles"
Weightlifting - "lifted weights 45 min", "weight training"'''

exercise_text = input("Tell me which exercises you did: ")

parameters = {
  "query": exercise_text,
  "weight_kg": 90,                  #// Optional: Weight in kg (1-500)
  "height_cm": 190,                 #// Optional: Height in cm (1-300)
  "age": 26,                        #/ Optional: Age (1-150)
  "gender": "male"                  #// Optional: "male" or "female"
}


headers = {
"Content-Type": "application/json",
"x-app-id": APP_ID,
"x-app-key": API_KEY,

}

BASE_URL = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"

response = requests.post(BASE_URL, headers=headers, json=parameters)
# print(response.status_code)
# print(response.text)      # ← debug first
print(response.json())

health_response = requests.get("https://app.100daysofpython.dev/healthz")
# print(health_response.status_code)
# print(health_response.text)
# print(health_response.json())



fetched_exercise = response.json()
for exercise in fetched_exercise["exercises"]:
    now = datetime.datetime.now()

    sheet_data_from_exercise = {
        "sheet1": {
            "Date": now.strftime("%d/%m/%Y"),
            "Time": now.strftime("%H:%M:%S"),
            "Exercise": exercise["name"].title(),
            "Duration": exercise["duration_min"],
            "Calories": exercise["nf_calories"]
        }
    }
sheet_url = "https://api.sheety./myWorkout/sheet1"



response = requests.post(sheet_url, json=sheet_data_from_exercise)
print(response.json())
print(response.status_code)
print(response.text)
