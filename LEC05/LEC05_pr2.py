word = input("Secret word: ")
letter = input("Letter: ")

count = 0
for char in word :
    count = count + 1
    if char == letter :
        break

if letter in word :
    print("Found it! Door", count)
else :
    print("There is no", letter)
