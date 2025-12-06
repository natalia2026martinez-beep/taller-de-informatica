#lista de 10 numeros guarda solo los pares
numeros_pares=[]
for i in range(10):
    if (i+1)%2==0:
        numeros_pares.append(i+1)
print("numeros pares:",numeros_pares)