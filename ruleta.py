import random
import registro

rojos = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
negros = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
verde = [0, "00"]
numeros = {num: "rojo" if num in rojos else "negro" if num in negros else "verde" for num in list(rojos) + list(negros) + list(verde)}

def girar_ruleta():
    numero = random.choice(list(numeros.keys()))
    color = numeros[numero]
    return numero, color

def apostar():
    saldo = registro.obtener_saldo()
    apuesta = []
    while True:
        print("tipos de apuestas:")
        print("1. Número")
        print("2. Color")
        print("3. Par/impar")
        print("4. Docena")
        print("5. Mitad")
        print("6. Enseñar apuestas")
        print("7. Apostar")
        
        opcion = int(input("Seleccione el tipo de apuesta (1-7): "))
       
        if opcion == 1:
            while True:
                print("¿A que numero le quieres apostar?")
                eleccion = int(input())
                if eleccion not in numeros:
                    print("Número inválido. Por favor, ingrese un número entre 00, 0 y 36.")
                else:
                    break
            print("¿Cuánto quieres apostar?")
            cantidad = int(input())
            entrada = {
                "tipo": "número",
                "eleccion": eleccion,
                "cantidad": cantidad}
            apuesta.append(entrada)
        elif opcion == 2:
            while True:
                print("¿A qué color quieres apostar? (rojo/negro)")
                eleccion = input().lower()
                if eleccion not in ["rojo", "negro"]:
                    print("Color inválido. Por favor, ingrese 'rojo' o 'negro'.")
                else:
                    break
            print("¿Cuánto quieres apostar?")
            cantidad = int(input())
            entrada = {
                "tipo": "color",
                "eleccion": eleccion,
                "cantidad": cantidad
            }
            apuesta.append(entrada)
        elif opcion == 3:
            while True:
                print("¿Par o impar?")
                eleccion = input().lower()
                if eleccion not in ["par", "impar"]:
                    print("Opción inválida. Por favor, ingrese 'par' o 'impar'.")
                else:
                    break
            print("¿Cuánto quieres apostar?")
            cantidad = int(input())
            entrada = {
                "tipo": "par/impar",
                "eleccion": eleccion,
                "cantidad": cantidad
            }
            apuesta.append(entrada)
        elif opcion == 4:
            while True:
                print("¿A qué docena quieres apostar? (1/2/3)")
                eleccion = input()
                if eleccion not in ["1", "2", "3"]:
                    print("Docena inválida. Por favor, ingrese '1', '2' o '3'.")
                else:
                    break
            print("¿Cuánto quieres apostar?")
            cantidad = int(input())
            entrada = {
                "tipo": "docena",
                "eleccion": eleccion,
                "cantidad": cantidad
            }
            apuesta.append(entrada)
        elif opcion == 5:
            while True:
                print("¿A qué mitad quieres apostar? (1/2)")
                eleccion = input()
                if eleccion not in ["1", "2"]:
                    print("Mitad inválida. Por favor, ingrese '1' o '2'.")
                else:
                    break
            print("¿Cuánto quieres apostar?")
            cantidad = int(input())
            entrada = {
                "tipo": "mitad",
                "eleccion": eleccion,
                "cantidad": cantidad
            }
            apuesta.append(entrada)
        elif opcion == 6:
            if not apuesta:
                print("No has realizado ninguna apuesta.")
            else:
                print("Apuestas actuales:")
                for idx, entrada in enumerate(apuesta, 1):
                    print(f"{idx}. {entrada['tipo']} - {entrada['eleccion']} - {entrada['cantidad']} monedas")
        elif opcion == 7:
            if not apuesta:
                print("No has realizado ninguna apuesta. Por favor, realiza al menos una apuesta antes de seleccionar 'Apostar'.")
                continue
            else:
                return apuesta
        else:
            print("Opción inválida. Por favor, seleccione una opción entre 1 y 7.")
        total_apostado = sum(entrada["cantidad"] for entrada in apuesta)
        if total_apostado > saldo:
            print(f"No tienes suficiente saldo para esa apuesta. Tu saldo actual es {saldo} monedas. Por favor, ajusta tus apuestas.")
            apuesta.pop()
            
def calcular_ganancias(apuesta, resultado):
    numero, color = resultado
    ganancias = 0
    
    for entrada in apuesta:
        if entrada["tipo"] == "número":
            if entrada["eleccion"] == numero:
                ganancias += entrada["cantidad"] * 36
        elif entrada["tipo"] == "color":
            if entrada["eleccion"] == color:
                ganancias += entrada["cantidad"] * 2
        elif entrada["tipo"] == "par/impar":
            if numero != 0 and numero != "00":
                if (entrada["eleccion"] == "par" and numero % 2 == 0) or (entrada["eleccion"] == "impar" and numero % 2 != 0):
                    ganancias += entrada["cantidad"] * 2
        elif entrada["tipo"] == "docena":
            if (entrada["eleccion"] == "1" and 1 <= numero <= 12) or (entrada["eleccion"] == "2" and 13 <= numero <= 24) or (entrada["eleccion"] == "3" and 25 <= numero <= 36):
                ganancias += entrada["cantidad"] * 3
        elif entrada["tipo"] == "mitad":
            if (entrada["eleccion"] == "1" and 1 <= numero <= 18) or (entrada["eleccion"] == "2" and 19 <= numero <= 36):
                ganancias += entrada["cantidad"] * 2            
    return ganancias

def jugar():
    print("Bienvenido a la ruleta")
    apuesta = apostar()
    total_apostado = sum(entrada["cantidad"] for entrada in apuesta)
    registro.actualizar_saldo(-total_apostado)
    resultado = girar_ruleta()
    print(f"El resultado de la ruleta es: {resultado[0]} ({resultado[1]})")
    ganancias = calcular_ganancias(apuesta, resultado)
    if ganancias > 0:
        print(f"¡Felicidades! Has ganado {ganancias} monedas.")
        registro.actualizar_saldo(ganancias)
    else:
        print("Lo siento, no has ganado esta vez. ¡Inténtalo de nuevo!")
    registro.agregar_historial("Ruleta", ganancias - total_apostado)