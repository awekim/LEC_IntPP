birthdate = {}

for i in range(5):
    input_name = input("Name: ")
    input_birth = int(input("Birthday: "))
    birthdate[input_name] = input_birth

name=input("Insert name of person: ")
print(birthdate[name]) 
