import requests
from datetime import datetime,timedelta

time_now = datetime.now()

# This is Barishal 
MY_LAT = 22.712647
MY_LNG = 90.351848

parameters = {
    "lat" :MY_LAT,
    "lng" :MY_LNG,
    "tzid" : "Asia/Dhaka"
}

response = requests.get(url="https://api.sunrise-sunset.org/json",params=parameters)
response.raise_for_status()
data = response.json()
sunrise = data["results"]["sunrise"]
sunset = data["results"]["sunset"]
sun_time = (sunrise,sunset)

print(sun_time)
print(time_now.strftime("%I:%M:%S %p"))
