# Empty dictionary
my_dict = {}

player = {"name": "Cantona", "nationality": "France", "number": 7}

print(player["name"])  # Cantona
print(player["job"])  # no key

# changing dictionaries: Add or update
player["nationality"] = "England"
player["email"] = "catona7@manutd.com"

print(player)

# remove
del player["email"]
number = player.pop("number")
print(player)
player.clear()  # remove all items
print(player)  # {}

print(player.keys())  # get all key
print(player.values())  # get all valeus

if "name" in player:
    print("Player found!")
