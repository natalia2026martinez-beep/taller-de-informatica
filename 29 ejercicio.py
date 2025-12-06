diccionario= {"Ana":5.0,"Juan":4.5,"Luis":3.8, "Marta":4.2, "Sofia":4.7}
for ganador, nota in diccionario.items():
 while True:
    ganador=max(diccionario, key=diccionario.get)
    nota=diccionario[ganador]
    break

print(f"campeon : {ganador} con nota: {nota}")
