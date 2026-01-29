from Validaciones import transacciones, limpiar_transacciones, altas, usuario
from reporte import total, promedio, alto, bajo

print("Hola", usuario, "te damos la bienvenida al resultado de tus datos proporcionados")

print("Estas son tus transacciones: ", transacciones)
transacciones_limpias = limpiar_transacciones(transacciones)

print("Estas son tus transacciones limpias, sin 0s: ", limpiar_transacciones(transacciones))
transacciones_altas = altas(transacciones_limpias)

print("Estos son tus datos mas altos: ", altas(transacciones_limpias))

print("Esta es la suma total de tus datos: ", total(transacciones_altas))

print("Este es el promedio de tus datos: ", promedio(transacciones_altas))

print("Este es el valor mas alto de tus datos: ", alto(transacciones_altas))

print("Este es el valor mas bajo de tus datos: ", bajo(transacciones_altas))