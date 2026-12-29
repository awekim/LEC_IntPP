num1 = int(input("Insert first number: "))
num2 = int(input("Insert second number: "))
num3 = int(input("Insert third number: "))
num4 = int(input("Insert fourth number: "))
num5 = int(input("Insert fifth number: "))

numbers = [num1, num2, num3, num4, num5]

for i in range(0, len(numbers)):
    for j in range(0, len(numbers)-1):
        if numbers[j] < numbers[j+1]:
            temp = numbers[j]
            numbers[j] = numbers[j+1];
            numbers[j+1] = temp

print(numbers)
print("the largest number - the smallest number:", int(numbers[0])-int(numbers[4]))




