amount= int(input("Enter your transaction amount : "))

if amount > 1000 :
    comm = amount * 0.05
elif amount > 500 :
    comm = amount * 0.07
elif amount > 200 :
    comm = amount * 0.1
else :
    comm = 15

print("Transaction amount = ", amount, "and commission = ", comm)
