from copy import deepcopy

numList = [1,3,5,7,9]
numshallow = numList
numdeep = deepcopy(numList)

print("numList = ", numList)
print("numshallow = ", numshallow)
print("numdeep = ", numdeep)
