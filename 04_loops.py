# for loop
for index in range(5):
    print(index)

for i in range(1, 6):
    print(i)  # 1, 2, 3, 4, 5

for i in range(0, 10, 2):
    print(i)  # 2, 4, 6, 8

for i in range(4):
    if i == 2:
        break
    print(i)  # 0, 1

name = "Benjamin"
for letter in name:
    print(letter)

cars = ["Ferrari", "Lexus", "Acura"]
for car in cars:
    print(f"I'd like to drive {car}")

# while loop
count = 1
while count <= 10:
    print(count)
    count += 1

    # Fizz Buzz

    for i in range(1, 31):
        print_this = ""
        if i % 3 == 0 and i % 5 == 0:
            print_this = "Fizz/Buzz"
        elif i % 3 == 0:
            print_this = "Fizz"
        elif i % 5 == 0:
            print_this = "Buzz"
        else:
            print_this = i
        print(print_this)

# short version
"""(i % 3 == 0) evaluates to True or False 
    True = 1 and False = 0
    "Fizz"*1 = "Fizz" or "Fizz"*0 = " " 
    (+) for concatenation"""

for i in range(1, 31):
    print("Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or i)
