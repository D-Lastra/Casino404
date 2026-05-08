import random
import registro

CARTAS_VALORES = {"A": 11, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 10, "Q": 10, "K": 10}
PALOS = ["Corazones", "Diamantes", "Tréboles", "Picas"]

def generar_baraja():
    baraja = []
    for palo in PALOS:
        for valor in CARTAS_VALORES:
            baraja.append((f"{valor} de {palo}", CARTAS_VALORES[valor]))
    random.shuffle(baraja)
    return baraja

def reparto(baraja):
    return baraja.pop()

def calcular_total(mano):
    total = sum(carta[1] for carta in mano)
    ases = sum(1 for carta in mano if carta[0].startswith("A"))
    while total > 21 and ases > 0:
        total -= 10
        ases -= 1
    return total

def mostrar_mano(nombre, mano):
    print(f"\n{nombre}:")
    for carta in mano:
        print(f"  {carta[0]}")
    print(f"  Total: {calcular_total(mano)}")

def jugar(apuesta):
    registro.actualizar_saldo(-apuesta)
    baraja = generar_baraja()
    mano_jugador = [reparto(baraja), reparto(baraja)]
    mano_dealer = [reparto(baraja), reparto(baraja)]

    print(f"\nDealer muestra: {mano_dealer[0][0]}")
    mostrar_mano("Tu mano", mano_jugador)

    while True:
        total = calcular_total(mano_jugador)
        if total > 21:
            print("\n¡Te pasaste de 21! Perdiste.")
            registro.agregar_historial("Blackjack", -apuesta)
            return
        if total == 21:
            print("\n¡21 exacto!")
            break
        eleccion = input("\n¿Quieres pedir carta (si) o plantarte (no)? ").strip().lower()
        if eleccion == "si":
            mano_jugador.append(reparto(baraja))
            mostrar_mano("Tu mano", mano_jugador)
        elif eleccion == "no":
            break
        else:
            print("Escribe 'si' o 'no'.")

    print("\n--- Turno del dealer ---")
    mostrar_mano("Dealer", mano_dealer)
    while calcular_total(mano_dealer) < 17:
        mano_dealer.append(reparto(baraja))
        mostrar_mano("Dealer", mano_dealer)

    total_jugador = calcular_total(mano_jugador)
    total_dealer = calcular_total(mano_dealer)

    if total_dealer > 21:
        print(f"¡El dealer se pasó! GANASTE +{apuesta}")
        registro.actualizar_saldo(apuesta * 2)
        registro.agregar_historial("Blackjack", apuesta)
    elif total_jugador > total_dealer:
        print(f"¡GANASTE! +{apuesta}")
        registro.actualizar_saldo(apuesta * 2)
        registro.agregar_historial("Blackjack", apuesta)
    elif total_dealer > total_jugador:
        print(f"Perdiste. -{apuesta}")
        registro.agregar_historial("Blackjack", -apuesta)
    else:
        print("¡Empate! Recuperas tu apuesta.")
        registro.actualizar_saldo(apuesta)
        registro.agregar_historial("Blackjack", 0)
    
    input("\nPresiona Enter para volver al menú...")