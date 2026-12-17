word = input("Insert words: ")
wordList = []

word = word.lower()
for ch in word :
    wordList.append(ch)
print(wordList)

wordList.sort()
print(wordList)

while wordList[0] == ' ':
    wordList.remove(' ')
print(wordList)

