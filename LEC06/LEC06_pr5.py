name = input("Insert name: ")
nameList = [] 

for ch in name :
   nameList.append(ch)
print(nameList)

chDel = input("Insert letter to delete: ")
count = 0

for ch in nameList :
  if ch == chDel :
     count = count + 1
for i in range(count) :
  nameList.remove(chDel)

print(nameList)

