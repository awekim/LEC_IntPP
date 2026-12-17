List01 = ['apple', 'banana', 'quiz', 'hi', 'bye']
List02 = ['Korea', 'hi', 'LOL', 'Python', 'apple']

for i in range(len(List01)):
    if List01[i] in List02:
        List02.remove(List01[i])

print("List 1: ", List01)
print("List 2: ", List02)

List03 = List01 + List02
print("List 1 and 2: ", List03)
List03.sort()
print("List 1 and 2: ", List03)
