print("Hello, World!")

import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200

first_name = "Park" * 2
age = 38
is_working = True

"""
This is a multi-line comment
"""
print("My name is " + first_name + " and I'm " + str(age))

# use f-string
message = f"This is {first_name}. I am {age}"
print(message)

stars = "*" * 5
print(stars)

# String length
last_name = "Martinez"
print(f"Length of {last_name} is {len(last_name)}")

# Python follows math rules (PEMDAS): Parentheses always first, Multiplication & division go left → right,Addition & subtraction go left → right

print((5 + 2) * 3)  # 21
print(2 + 3 * 4 - 1)  # 13
print(10 - 6 / 2 * 3)  # 1.0
