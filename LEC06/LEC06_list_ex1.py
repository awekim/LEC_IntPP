cheeses = ['Cheddar', 'Edam', 'Gouda']
numbers = [1, 3, 5, 7, 9, 11]

for cheese in cheeses :
    print(cheese)

for i in range(len(numbers)) :
    numbers[i] = numbers[i] * 2
    print(numbers[i])
print(numbers)

