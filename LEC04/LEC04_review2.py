rain = "N"
tired = "N"
money = 12000

if rain == "Y" or tired == "Y" :
    print("Order delivery")
elif money >= 20000 :
    print("Eat Korean BBQ")
elif money >= 5000 :
    print("Eat ramyeon")
else :
    print("Cook at home")
