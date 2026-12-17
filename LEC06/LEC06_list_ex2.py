fruit_1 = ['apple', 'blueberry', 'watermelon', 'banana']
fruit_2 = ['strawberry', 'lemon', 'melon']
fruit_3 = fruit_1 + fruit_2

print("fruit_1:", fruit_1)
print("fruit_2:", fruit_2)
print("fruit_3:", fruit_3)

fruit_3.append('orange')
print("new fruit_3 with orange:", fruit_3)

fruit_3.sort()
print("new fruit_3 sorted:", fruit_3)

fruit_3.remove('apple')
print("new fruit_3 without apple:", fruit_3)

index=len(fruit_3)
i=0
while i < index:
    if fruit_3[i][0] == "b" :
        fruit_3.remove(fruit_3[i])
        i=i-1
        index=index-1  
    i=i+1
print("remove all 'B' elements = ", fruit_3)

