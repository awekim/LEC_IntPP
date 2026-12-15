balance = int(input("Amount of money you have: "))
cost = int(input("Price of product you want to buy: "))
num = int(input("Quantity of product you want to buy: "))

for i in range(1, num+1):
    if balance - cost >= 0 :
        balance = balance - cost
        print("Purchase", i, " product (s). The balance is", balance, "won.")
    else :
        print("Out of budget. The balance is", balance, "won.")
        break
