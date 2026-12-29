jellies = input("Jellies: ")
bag = []

for ch in jellies :
    bag.append(ch)
print(bag)

color = input("Favorite color: ")
count = 0
for ch in bag :
    if ch == color :
        count = count + 1

for i in range(count) :
    bag.remove(color)
print(bag)
print("Eaten:", count)
