import registro
from juegos import tragamonedas as tragamonedas
from juegos import Hi_Lo as Hi_Lo
from juegos import ruleta as ruleta
from juegos import buscaminas as buscaminas
from juegos import blackjack as blackjack


while True:
    print("Bienvenido al Casino Virtual")
    print("1. Jugar Tragamonedas")
    print("2. Jugar Hi-Lo")
    print("3. Jugar Ruleta")
    print("4. Jugar Buscaminas")
    print("5. Jugar Blackjack")
    print("6. Ver Historial de Juegos")
    print("7. Borrar Historial de Juegos")
    print("8. Salir")
    
    opcion = input("Selecciona una opción: ")
    
    if opcion == '1':
        apuesta = int(input("Ingresa tu apuesta para Tragamonedas: "))
        registro.obtener_saldo()
        if apuesta > registro.obtener_saldo():
            print("No tienes suficiente saldo para esa apuesta. Por favor, ingresa una cantidad menor.")
            continue
        else:
            tragamonedas.jugar(apuesta)
    elif opcion == '2':
        apuesta = int(input("Ingresa tu apuesta para Hi-Lo: "))
        if apuesta > registro.obtener_saldo():
            print("No tienes suficiente saldo para esa apuesta. Por favor, ingresa una cantidad menor.")
            continue
        else:
            Hi_Lo.jugar(apuesta)
    elif opcion == '3':
        ruleta.jugar()
    elif opcion == '4':
        apuesta = int(input("Ingresa tu apuesta para Buscaminas: "))
        if apuesta > registro.obtener_saldo():
            print("No tienes suficiente saldo para esa apuesta. Por favor, ingresa una cantidad menor.")
            continue
        else:
            buscaminas.jugar(apuesta)
    elif opcion == '5':
        apuesta = int(input("Ingresa tu apuesta para Blackjack: "))
        if apuesta > registro.obtener_saldo():
            print("No tienes suficiente saldo para esa apuesta. Por favor, ingresa una cantidad menor.")
            continue
        else:
            blackjack.jugar(apuesta)
    elif opcion == '6':
        historial = registro.obtener_historial()
        if not historial:
            print("No hay historial de juegos.")
        else:
            for entrada in historial:
                print(f"{entrada['fecha']}: {entrada['juego']} - {'Ganancia' if entrada['cantidad'] > 0 else 'Pérdida'} de {abs(entrada['cantidad'])} monedas")
            print(f"Saldo actual: {registro.obtener_saldo()} monedas")
    elif opcion == '7':
        confirmacion = input("¿Estás seguro de que quieres borrar el historial? (si/no): ").lower()
        if confirmacion == 'si':
            registro.borrar_historial()
            print("Historial borrado.")
        else:
            print("Operación cancelada.")
    elif opcion == '8':
        print("Gracias por jugar. ¡Hasta la próxima!")
        break
    else:
        print("Opción no válida, por favor intenta de nuevo.")