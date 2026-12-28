days = 0
while days <= 0 :
    days = int(input("How many days was the trip? "))

count = 1
total = 0
while count <= days :
    money = int(input("Money spent (won): "))
    total = total + money
    count = count + 1

print("Average per day:", total / days)