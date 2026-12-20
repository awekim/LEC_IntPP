info = {'name':'Daniel Kim', 'age': 19, 'address': 'Incheon',
        'major': 'engineering'}
print(info)
print(info['name']+ "\'s information is saved.") 
print(info.keys()) 
key = input("Insert information you want to know: ") 
print(info.get(key))
