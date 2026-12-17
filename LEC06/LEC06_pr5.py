msg = input("Write down a sentence: ") 
msgList = msg.split()
print("List: ", msgList)

Remove_Word = input("Insert a letter you want to remove: ")
msgList.remove(Remove_Word)
print("List: ", msgList)

Add_Word = input("Insert a letter you want to add: ")
msgList.append(Add_Word)
print("List: ", msgList)

delimiter = " "
Str = delimiter.join(msgList)
print("String: ", Str)
