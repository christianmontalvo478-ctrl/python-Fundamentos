print("=== SISTEMA DE PROCESAMIENTO ===")
pregunta = input("Deseas inicar el programa? (si/no): ").strip().lower()
while pregunta != "si" and pregunta != "no":
    print("Invalido")
    pregunta = input("Deeas inicar el programa? (si/no): ")
if pregunta == "si":
    print("Ejecutando proceso...")
    print("Error durante el proceso")
    intentos = 0
    pregunta = input("Deseas reintentar? (si/no): ").strip().lower()
    cancelado = False
    while intentos <= 2:
        while pregunta != "si" and pregunta != "no":
            print("Invalido")
            pregunta = input("Deseas reintentar? (si/no): ")
        if pregunta == "no":
            cancelado = True
            print("Proceso cancelado por el usuario")
            break 
        else:
            intentos += 1
            print("Ejecutando proceso...")
            print("Error durante el proceso")
            pregunta = input("Deseas reintentar? (si/no): ")
        if not cancelado and intentos == 3:
            print("Proceso fallido tras 3 intentos")
else:
    print("Proceso cancelado por el usuario")