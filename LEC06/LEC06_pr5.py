toppings = input("Toppings: ")
bowl = toppings.split()
print("Bowl:", bowl)

extra = input("Add: ")
bowl.append(extra)

no = input("Leave out: ")
bowl.remove(no)
print("Bowl:", bowl)

ticket = " + ".join(bowl)
print("Ticket:", ticket)

