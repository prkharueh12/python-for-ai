def greeting(name):
    print(f"Hello {name}, it is nice to see you")

    greeting("Bruno")


# return multiple values
def get_min_max(numbers):
    return min(numbers), max(numbers)


mins, maximum = get_min_max([9, 6, 4, 1, -2])
print(f"Min: {mins}, Max: {maximum}")


# a,b == 10 or a+b == 10
# abs is absolute number
def love10(a, b):
    return 10 in (a, b) or a + b == 10 or abs(a + b) == 10


print(love10(3, 5))
