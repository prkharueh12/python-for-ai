"""
requests - Make web requests
pandas - Work with data tables
beautifulsoup4 - Parse HTML
openai - Use AI models
python-dotenv - Manage secrets
"""

import math
from math import sqrt, pi

import random
import datetime
import os
import json

# import with alias **already pip install
import sys
import requests
import pandas as pd

print(sqrt(16))

numbers = random.randint(1, 10)  # include 1 and 10
print(f"Random number: {numbers}")

cars = ["Ferrari", "McLaren", "BMW", "Lamborghini"]
car_drive = random.choice(cars)
print(f"Today, I will drive {car_drive}")

today = datetime.date.today()
print(f"Today: {today}")

current_dir = os.getcwd()
print(current_dir)

# dictionaries
data = {"name": "Park", "age": 38}
jason_string = json.dumps(data)
print(jason_string)

print(
    sys.executable
)  # show c:\Users\PARK12\Documents\WebDevCourse\PythonProjects\python-for-ai\venv\Scripts\python.exe. system should be using this env.

response = requests.get("https://jsonplaceholder.typicode.com/users")
if 200 == response.status_code:
    data = response.json()
    print(data)
else:
    print("Status code error")

data = {
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "city": ["NYC", "LA", "Chicago"],
}
df = pd.DataFrame(data)
print(df)
print(df.to_string(index=False))
