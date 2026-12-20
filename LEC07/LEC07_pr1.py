def exchange(listN,i,j) :
    temp = listN[i]
    listN[i] = listN[j]
    listN[j] = temp

nums=[1,3,5,7,9,11]
fr=['apple', 'banana', 'bluberry', 'lemon', 'melon']

exchange(nums,0,1)
exchange(fr,0,1)
print("exchange index 0,1 = ", nums)
print(fr)
