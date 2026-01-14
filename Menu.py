print("Bienvenido Usuario")
pregunta = input("¿Que quieres hacer?").strip().lower()
if pregunta == "saludar":
    print("Hola")
elif pregunta == "adios":
    print("Yayosh")
elif pregunta == "ayuda":
    print("Opciones: Saludar, Despedir")
else:
    print("No disponible")
while pregunta != "saludar" and pregunta != "despedir":
    pregunta = input("¿Que quieres hacer?").strip().lower()
    if pregunta == "saludar":
        print("Hola")
    elif pregunta == "adios":
        print("Yayosh")
    elif pregunta == "ayuda":
        print("Opciones: Saludar, Despedir")
    else:    
        print("No disponible")