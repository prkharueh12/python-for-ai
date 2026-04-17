numbers = {22, 65, 8, 5, 23}
cars = set(["Lexus", "Acura", "Subaru", "Kia"])
print(cars)
print(sorted(cars))

# add items
cars.add("BMW")

# remove
cars.remove("Tesla")  # error if not found
cars.discard("Tesla")  # no error if no found

if "Subaru" in cars:
    print("Item found!")

    # from a list remove dupolicate using sets
    # But giving randome order not original
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Sunday"]
    unique_days = list(set(days))
    print(unique_days)  # still in list

    unique_days.sort()
    print(unique_days)
    print(sorted(unique_days))

    

    if "Saturday" in unique_days:
        print("Day found!")
    else:
        print("Not found!!")
