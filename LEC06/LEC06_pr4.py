num = int(input("Number of list element: "))
NewList = []


for i in range(num):
    print(i, "th")
    t = input("element: ")
    tempList = [t]
    NewList = NewList + tempList

print(NewList)


