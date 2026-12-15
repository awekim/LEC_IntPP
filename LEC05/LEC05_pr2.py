word = input("Insert word: ")
letter = input("Insert the letter: ")

count = 0

for char in word :
    count = count + 1
    if char == letter:
        break

if letter not in word:
    print(letter, "is not in", word)
else :  
    print("The position of", letter, "in", word, "is", count)
    
    