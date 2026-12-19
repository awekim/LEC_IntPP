import random

namelist= []
oxlist= []

count = int(input("Insert number of people: "))

for i in range (count) :
    name = input("Insert name: ")
    namelist.append(name)

for i in range (count) :
    oxlist.append(random.choice(['o', 'x']))
    
t = list(zip(namelist, oxlist))
print(t)
