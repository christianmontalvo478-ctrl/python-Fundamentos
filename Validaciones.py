transacciones = [1200, 450, 3000, -50, 800, 1500, 0, 2200]
usuario = "Christian"


def limpiar_transacciones(transacciones):
    mayores = []
    for n in transacciones:
        if n > 0:
            mayores.append(n)
    return mayores
    
def altas(limpiar_transacciones):
    mayores = []
    for n in limpiar_transacciones:
        if n >= 1000:
            mayores.append(n)
    return mayores         
    
            