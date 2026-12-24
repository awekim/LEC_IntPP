height = float(input("Insert your height (m): "))
weight = float(input("Insert your weight (kg): "))
bmi = weight / (height * height)
if bmi < 18.5:
    print("Your BMI is", bmi, "and your status is underweight.")
elif bmi < 23:
    print("Your BMI is", bmi, "and your status is healthy weight.")
elif bmi < 25:
    print("Your BMI is", bmi, "and your status is overweight.")
elif bmi < 30:
    print("Your BMI is", bmi, "and your status is obesity I.")
elif bmi < 40:
    print("Your BMI is", bmi, "and your status is obesity II.")
else:
    print("Your BMI is", bmi, "and your status is obesity III.")
