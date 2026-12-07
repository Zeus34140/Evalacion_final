


clientes = [
    [101, 220, 10],
    [102, 45, 5],
    [103, 120, 6],
    [104, 200, 4],
    [105, 50, 2]
]



def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        resultado = "Alto"

    elif duracion < 60 or clics < 3:
        resultado = "Bajo"

    else:
        resultado = "Medio"

    return resultado



print("--------------------------------------")
print(" INFORME DE COMPROMISO DE CLIENTES")
print("--------------------------------------")

for cliente in clientes:

    id_cliente = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    compromiso = clasificar_compromiso(duracion, clics)

    print("ID del cliente:", id_cliente)
    print("Duracion de la sesion:", duracion, "segundos")
    print("Numero de clics:", clics)
    print("Nivel de compromiso:", compromiso)
    print("--------------------------------------")

print("Proceso terminado.")
