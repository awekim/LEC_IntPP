last = int(input("Last table: "))

for i in range(2, last + 1) :
    print("=" * 15)
    for j in range(2, 10) :
        print(i, "*", j, "=", i * j)
