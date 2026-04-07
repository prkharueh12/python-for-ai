message = "I am practicing mindfullness am wishing for the best"

#Check existing
print("mindfullness" in message)
print(message.startswith("I"))
print(message.endswith("best"))
print(len(message)) #52
print(type(len(message))) #int

#Find position
print(message.find("best")) #48
print(message.count("am")) #2

#Replace
new_msg = message.replace("am", "was")
print(new_msg)