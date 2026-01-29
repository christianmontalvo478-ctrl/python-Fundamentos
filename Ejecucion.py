from Logica import saludar, peticion, suma, promedio, mayor, menor, producto, diferencia, resta
nombre = input("Hola usuario, como te llamas?: ")

print(saludar(nombre))

a = int(input("Elige tu primer numero: ").strip())
b = int(input("Elige tu segundo numero: ").strip())
c = int(input("Elige tu tercer y ultimo digito: ").strip())

print(peticion(nombre, a, b, c))

print(suma(nombre, a, b, c))
print(resta(a, b, c))
print(promedio(nombre, a, b, c))
print(f"Tu numero mayor es: ", mayor(a, b, c))
print(f"Tu numero menor es: ", menor(a, b, c))
print(producto(nombre, a, b, c))
print(f"Hola {nombre}, tu diferencia es de:, {diferencia(a, b, c)}")





