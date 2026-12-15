numofnum = 0
count = 1
sum = 0

while numofnum <= 0 :
    numofnum = int(input("Insert number of integers: "))

while count <= numofnum :
    num = float(input("Insert values: "))
    count = count +1
    sum = sum + num

print("Average: ", sum / numofnum)
