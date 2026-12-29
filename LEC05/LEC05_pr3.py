order = input("Your order: ")
stamps = 0

for char in order :
    if char == "a" :
        stamps = stamps + 1

print("Stamps:", stamps)
