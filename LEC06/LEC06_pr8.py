fruit=[]
print("If you want to stop, type zzz !!")

while True:
    f = input("write your favorite fruit : ")
    if f == 'zzz':
        break
    else :
        fruit.append(f)
      
print("fruit list:",fruit, "number of fruit: ", len(fruit))





