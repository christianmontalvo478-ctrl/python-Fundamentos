def total(altas):
    total = 0
    for n in altas:
        total += n
    return total 

def promedio(transacciones):
    total = 0
    for n in transacciones:
        total += n
    cantidad = len(transacciones)
    if cantidad == 0:
        return 0
    return total / cantidad
    
def alto(transacciones):
    mayor = transacciones[0]
    for n in transacciones:
        if n > mayor:
            mayor = n
    return mayor 
    
def bajo(transacciones):
    menor = transacciones[0]
    for n in transacciones:
        if n < menor:
            menor = n
    return menor        