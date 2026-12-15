num = int(input("Multiplication Table for ? : "))

for i in range(2, num+1, 1) :
    print("="*20)
    for j in range(2, 10, 1) :
        print(i, "*", j, " = ", i * j)


