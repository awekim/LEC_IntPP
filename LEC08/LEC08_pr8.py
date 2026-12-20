phone = {}
def add_phonenumber(n):
    for i in range(n):
        index = input('Name: ')
        phonenumber = int(input('Phone: '))
        phone[index] = phonenumber
    return phone

phonebook = add_phonenumber(3)
print(phonebook.keys())
print(phonebook.values())

