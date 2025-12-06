temperaturas=[25,30,15,20,10,5,0,-5]
for meni,maxi in enumerate(temperaturas):
    try:
        maxi=max(temperaturas)
        mini=min(temperaturas)
        prom=(maxi+mini)/2
        print("la temperatura minim es:",mini)
        print("la temperatura maxima es:",maxi)
        print("la temperatura promedio:",prom)  
    except ValueError:
        print("error en los datos de temperatura")
