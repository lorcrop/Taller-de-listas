edades=["17","16","15","18","16"]
musica=["rock"," pop"," rap"," reggaeton"," salsa"]
import math
#promedio de edades
promedio=sum(int(edad) for edad in edades)/len(edades)
print("El promedio de edades es: "+str(promedio))

#mayores de 15
mayores=[edad for edad in edades if int(edad) > 15]
print("edades > 15: "+str(mayores))

#fans del rock
fans_rock=[genero for genero in musica if genero=="rock"]
print("fans del rock: "+str(fans_rock))