members = [['kim', 100, 78], ['park', 92, 82], ['lee', 91, 95]]

for i in range(len(members)):
    print(members[i][0])
    sum=0
    for j in range(1, len(members[i])):
        sum = sum + members[i][j]

    print("sum=", sum, "average=",sum/j)

