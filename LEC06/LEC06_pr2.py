msg = input("Message: ")
word = input("Magic word: ")

index = msg.find(word)

if index == -1 :
    print("Minji is calm today.")

else :
    end = index + len(word)
    print(msg[:end] + msg[end:].upper())
