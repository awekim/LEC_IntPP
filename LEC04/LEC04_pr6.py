pwd = "????"
count = 1

while pwd != "2021" and count <= 3:
    pwd = input("Insert Password: ")
    count = count + 1

if pwd == "2021" :
    print("Access Granted.")
elif count > 3 :
    print("You have made all three attempts, but they are all failed.")
    print("No additional attempts are allowed.")

