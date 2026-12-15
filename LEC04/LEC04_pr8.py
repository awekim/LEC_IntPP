name = "???"
count = 1

while name[0] != "A" and name[0] != "B" and name[0] != "C" and count <= 5 :
    name = input ("Insert your first name: ")
    count = count +1

if count > 5 :
    print("You have only five shots.")
else :
    print("Your first name starts either with A or B or C.")
