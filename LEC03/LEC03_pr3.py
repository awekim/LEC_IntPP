sci = float(input("Your Science grade: "))
eng = float(input("Your English grade: "))
math = float(input("Your Math grade: "))

avg = (sci + eng + math) / 3

if avg >= 60:
    print("Your average grade is", avg, "and you are passed.")
else:
    print("Your average grade is", avg, "and you are failed.")
