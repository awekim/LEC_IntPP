money = 3000
doll = "N"

while doll != "Y" and money >= 1000 :
    money = money - 1000
    doll = input("Did you get it? (Y/N) ")

print("Money left:", money)
