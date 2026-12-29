str = input("Insert string: ")
uppercount = 0
lowercount = 0
etccount = 0

swapstr = str.swapcase()
print("Result: ", swapstr)

for ch in swapstr :
    if ch.isupper() :
        uppercount +=1
    elif ch.islower() :
        lowercount +=1
    else :
        etccount +=1

print("# of upper letters:", uppercount)
print("# of lower letters:", lowercount)
print("# of non-upper/-lower letters:", etccount) 
