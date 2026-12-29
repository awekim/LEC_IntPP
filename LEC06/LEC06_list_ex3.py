fq= [[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]

for i in range(5): 
    for j in range(6): 
        fq[i][j] = i+j 
    print(i,"th row : ", fq[i])

print("="*50)
print("all : ", fq)
print("="*50)
