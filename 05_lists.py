my_empty_list = []

mix_list = ["Tesla", 2026, True, 3.14]

print(2026 in mix_list)

# Slicing
manU_players = ["Lammene", "Yoro", "Shaw", "Mainoo"]
print(manU_players[0:2])  # ['Lemmene', 'Yoro']
print(manU_players[1:])  # ['Yoro', 'Shaw', 'Mainoo']

# Run items
nums = [1, 2, 3, 4, 5]

nums[:]  # [1, 2, 3, 4, 5]  whole list, step 1 (default)
nums[::2]  # [1, 3, 5]        every 2nd element
nums[::3]  # [1, 4]           every 3rd element
nums[::-1]  # [5, 4, 3, 2, 1]  whole list, stepping backwards
nums[::-2]  # [5, 3, 1]        every 2nd element, backwards

# Add items
manU_players.append("Cuhna")
print(manU_players)
manU_players.insert(2, "Mbeomo")  # insert the item at index 2
print(manU_players)

# Remove items
remove_item = "shaw"
if remove_item in manU_players:
    manU_players.remove("Yoro")
    print(f"{remove_item} has been sucessfully removed!")
    manU_players.append(remove_item)
else:
    print(f"The item {remove_item} not found!")

last = manU_players.pop()  # remove and return last
del manU_players[0]  # remove by index
print(manU_players)

# List methods
numbers = [35, 64, 12, 7, 5, 7]

print(len(numbers))  # 6
print(numbers.count(7))  # 2
print(numbers.index(12))  # which index for the item12 is located? #2

# Sorting
numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

my_new_list = numbers.copy()
print(my_new_list)


# Interview Question
"""Transform each number → its square
  Sort the result in ascending order"""
nums = [-4, -1, 0, 3, 10]
result = []

for mul in nums:
    result.append(mul * mul)

result.sort()
print(result)
