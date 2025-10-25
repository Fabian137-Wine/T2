import random as rnd
fil = col = int(input("Filas y Columnas: "))
matriz = []

for i in range(fil):   
    m = []
    for j in range(col):
        m.append(chr(rnd.randint(97, 122))+chr(rnd.randint(97, 122))+chr(rnd.randint(97, 122))+chr(rnd.randint(97, 122)))   
    matriz.append(m)  


    vocales = "aeiouáéíóú"
    cont = 0

print("\nMATRIZ:")

for i in range(fil):
    for j in range(col):
        print(matriz[i][j], end=" ")
    print()


for i in range(fil):
    for j in range(col):
        for letra in matriz[i][j]:
            
            if letra in vocales:
                cont += 1
                break;

print(f"La matriz tiene {cont} palabras con vocal(es). ")
    






