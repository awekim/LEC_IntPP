sci = float(input("Your Science grade: "))
eng = float(input("Your English grade: "))
math = float(input("Your Math grade: "))
avg = (sci + eng + math) / 3
if avg >= 60 and sci >= 50 and eng >= 50 and math >= 50 :
    print("Your average grade is", avg, "and all the courses are above 50.")
    print("You are passed.")
else:
    if avg >= 60 :
        print("Your average grade is", avg, "but one of your courses are below 50.")
        print("You are failed.")
    else:
        print("Your average grade is", avg, "and you are failed.")
