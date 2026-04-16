# ingresar datos de lista
def obtener_primeros_dos_elementos(lista):
    # Verificar que la lista no este vacia
    if lista:
        # verificar que la lista tenga al menos 2 elementos
        if(len(lista)>=2):
            return (lista[0], lista[1])
        else:
            return "La lista no tiene suficientes elementos"
    else:
        return "La lista esta vacia"

# invocar la funcion 
lista_1=[]
resultado=obtener_primeros_dos_elementos(lista_1)
print(resultado)