message = "I am practicing mindfullness am wishing for the best"

# Check existing
print("mindfullness" in message)
print(message.startswith("I"))
print(message.endswith("best"))
print(len(message))  # 52
print(type(len(message)))  # int

# Find position
print(message.find("best"))  # 48
print(message.count("am"))  # 2

# Replace
new_msg = message.replace("am", "was")
print(new_msg)


# Unique word in sentence
text = "Python is fun fun"
output = " ".join(dict.fromkeys(text.split()))
print(output)

seen = set()
result = []

for word in text.split():
    if word not in seen:
        seen.add(word)
        result.append(word)

output = " ".join(result)
print(output)
