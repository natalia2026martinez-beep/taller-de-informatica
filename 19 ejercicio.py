#dicionario de materias y notas promedio
materias_notas={"matematicas":4.5,"fisica":4.0,"quimica":3.8,"biologia":4.2}
for materia, nota in materias_notas.items():
   while True:
       maxi=max(materias_notas, key=materias_notas.get)
       mani=min(materias_notas, key=materias_notas.get)
       maprom=(maxi+mani)/2
       print("Promedio de notas:",maprom)
   break