# 3 numeros y cual es el mayor
num1=int(input("ingrese el primer numero: "))
num2=int(input("ingrese el segundo numero: "))
num3=int(input("ingrese el tercer numero: "))
mayor=num1
if num2>mayor:
    mayor=num2
if num3>mayor:
    mayor=num3
print("el numero mayor es:",mayor)