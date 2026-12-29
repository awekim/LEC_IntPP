fruits = ['kiwi', 'banana', 'blueberry']
fruits.append('apple')
fruits.sort()

i = 0
while i < len(fruits) :
    if fruits[i][0] == "b" :
        fruits.remove(fruits[i])
    else :
        i = i + 1
print(fruits)
