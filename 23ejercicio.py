# 5 paises 
paises={"colombia":"bogota","argentina":"buenos aires","brasil":"brasilia","chile":"santiago","peru":"lima"}
nombre_pais=input("ingrese el nombre de un pais: ").lower()
if nombre_pais in paises:
    print("la capital de",nombre_pais,"es",paises[nombre_pais])

else:
    print("no esta registrado")