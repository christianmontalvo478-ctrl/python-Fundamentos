def saludar(nombre):
    return f"Hola {nombre} Bienvenido!"
    
def peticion(nombre, a, b, c):
    return f"Hola {nombre} tus numeros a eleccion son: {a, b, c}"

def suma(nombre, a, b, c):
    return f"Hola {nombre} la suma de tus 3 digitos fue: {a + b + c}"
    
def resta(a, b, c):
    return f"Hola el resultado de tu resta es de: {a - b - c}"

def promedio(nombre, a, b, c):
    return f"Hola {nombre} el promedio de tus datos es: {a + b + c / 3} "

def mayor(a, b, c):
    mayor = a
    if b > mayor:
        mayor = b
    if c > mayor:
        mayor = c
    return mayor

def menor(a, b, c):
    menor = a
    if b < menor:
        menor = b
    if c < menor:
        menor = c
    return menor
        
def diferencia(a, b, c):
    return max(a, b, c) - min(a, b, c)
    
def producto(nombre, a, b, c):
    return f"Hola {nombre} tu producto es: {a * b * c}"
            
    