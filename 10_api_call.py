import requests

# Paris location
latitude = 48.85
longitude = 2.35

# Build API url
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)
# {
#     'latitude': 48.84,
#     'longitude': 2.36,
#     'timezone': 'GMT',
#     'elevation': 46.0,
#     'current_units': {
#         'temperature_2m': '°C'
#     },
#     'current': {
#         'time': '2025-08-01T08:30',
#         'temperature_2m': 20.0
#     }
# }

# Get data inside Json using dictionaries
temp = data["current"]["temperature_2m"]
print(f"Temperature in Paris: {temp}°C")


# converted temp
def c_to_f(c):
    return (c * 9 / 5) + 32


# create get_temp method
def get_temp_by_city(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    converted_Fahrenheit = c_to_f(
        data["current"]["temperature_2m"]
    )  # it could be " " as well
    return converted_Fahrenheit


print(f" Temperature in Colorado: {get_temp_by_city(39.55, 105.78)}°F")
print(f" Temperature in Bangkok: {get_temp_by_city(13.75, 100.50)}°F")
