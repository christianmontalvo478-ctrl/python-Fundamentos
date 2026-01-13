respuesta = input("Elige un numero del 1 al 20:").strip()
respuesta = int(respuesta)
if respuesta % 2 == 0:
    print("Par")
elif respuesta % 3 == 0:
    print("Multiplo de 3")
else:
    print("Impar")
pregunta = input("Te gusto tu numero?").strip().lower()
if pregunta == "si":
    print("Que bueno")
elif pregunta == "no":
    print("Me vale vrg jajajaj")
else:
    print("si te gusto que bueno, si no me vale madres")
for i in range (1,6):
    respuesta = input("Elige un numero del 1 al 20:").strip()
    respuesta = int(respuesta)
    if respuesta % 2 == 0:
        print("Par")
    elif respuesta % 3 == 0:
        print("Multiplo de 3")
    else:
        print("Impar")
    pregunta = input("Te gusto tu numero?").strip().lower()
    if pregunta == "si":
        print("Que bueno")
    elif pregunta == "no":
         print("Me vale vrg jajajaj")
    else:
         print("si te gusto que bueno, si no me vale madres")