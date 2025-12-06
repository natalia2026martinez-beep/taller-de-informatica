Nombre=input("ingrese su nombre: ")
lista_nombres=[]
while True:
    if Nombre=="fin":
        print("lista de nombres ingresados:",lista_nombres)
        break
    else:
        lista_nombres.append(Nombre)
        Nombre=str(input("ingrese su nombre: "))