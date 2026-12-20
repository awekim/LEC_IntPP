birthdate = { }

def add_birth(num):
    for i in range(num):
        input_name = input("Name: ")
        input_birth = input("Birthday: ")
        birthdate[input_name] = input_birth
    return birthdate
result = add_birth(5)
print(result)
name=input("Insert name of person: ")
print(result[name])

rm_name=input("Insert name that you want to remove: ")
print(result.pop(rm_name))
print(rm_name in result)
print(result)
