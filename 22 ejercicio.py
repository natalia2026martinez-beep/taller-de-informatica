# pide al usuario un texto y lo muestra cuantas vocales tiene 
texto=input("ingrese un texto: ")
vocales="aeiouAEIOU"
contador=0
for letra in texto:
    if letra in vocales:
        contador+=1
print("el texto tiene",contador,"vocales")
