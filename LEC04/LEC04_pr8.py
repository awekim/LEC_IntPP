name = "???"
count = 0

while name[0] != "A" and name[0] != "B" and name[0] != "C" and count < 5 :
    name = input("Insert your first name: ")
    count = count + 1

if name[0] == "A" or name[0] == "B" or name[0] == "C" :
    print("Free coffee!")
else :
    print("The event is over.")
    
    