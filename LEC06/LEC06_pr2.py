Input_Str = input("Insert string: ")
Input_find = input("Insert string to transform: ")
find_Length = len(Input_find)

Index = Input_Str.find(Input_find)

if Index == -1 :
    print("No string for transformation!")
else:
    beforeStr = Input_Str[0 : Index]
    changeStr = Input_Str[Index : Index+find_Length].upper()
    afterStr = Input_Str[Index+find_Length : ]
    result = beforeStr + changeStr + afterStr
    print(result)

