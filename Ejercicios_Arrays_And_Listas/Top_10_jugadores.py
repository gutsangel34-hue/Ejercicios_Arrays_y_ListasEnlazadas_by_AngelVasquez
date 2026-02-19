#Top 10 inicial
top10=[950,900,850,750,700,650,600,550,500]
def agregar_puntaje(puntaje):
    top10.append(puntaje) #añadir un nuevo puntaje
    top10.sort(reverse=True) #ordenar de mayor a menor
    if len(top10) > 10:
        top10.pop()
    print("Nuevo top 10:",top10)

agregar_puntaje(820)
agregar_puntaje(1000)
