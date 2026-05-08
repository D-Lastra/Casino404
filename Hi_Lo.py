import random
import registro

def generar_carta():
    palos = ['Corazones', 'Diamantes', 'Tréboles', 'Picas']
    valores= {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14, 'Joker': 15}
    palo = random.choice(palos)
    valor = random.choice(list(valores.keys()))
    if valor == 'Joker':
        return ['Joker', 15]
    return [f"{valor} de {palo}", valores[valor]]

def obtener_x(ronda):
    if ronda == 1:
        return 2
    elif ronda == 2:
        return 3
    elif ronda == 3:
        return 5
    else:
        return (3 * (ronda - 3) + 5)
    
def jugar(apuesta):
    registro.actualizar_saldo(-apuesta)
    saldo = registro.obtener_saldo()
    ronda = 1
    carta = generar_carta()
    while True:
        if ronda > 1:
            print("-----------------------------------")
            print("quieres seguir jugando? (sí/no)")
            respuesta = input().lower()
            if respuesta == 'no':
                break
        print(f"Ronda {ronda}: La carta es {carta[0]}")
        x = obtener_x(ronda)
        print(f"¿La próxima carta será mayor o menor que {carta[0]}? (mayor/menor)")
        eleccion = input().lower()
        carta_2 = generar_carta()
        print(f"La siguiente carta es {carta_2[0]}")
        if carta_2[0] == 'Joker':
            print("¡Has sacado un Joker! Has perdido automáticamente.")
            ganancia = 0
            break 
        if carta_2[1] == carta[1]:
            print("¡Empate! No ganas ni pierdes esta ronda.")
            carta = carta_2
            continue
        if (eleccion == 'mayor' and carta_2[1] > carta[1]) or (eleccion == 'menor' and carta_2[1] < carta[1]):
            ganancia = apuesta * x
            print(f"¡Correcto! tu ganancia actual es {ganancia} monedas.")
            carta = carta_2
            ronda += 1
        else:
            print("¡Incorrecto! Has perdido.")
            ganancia = 0
            break
    
    if ganancia > 0:
        print(f"Juego terminado. ganaste {ganancia-100} puntos")
    else:
        print(f"Juego terminado. perdiste {apuesta} puntos")
    print(f"Tu saldo actual es {saldo + ganancia} monedas.")
    registro.actualizar_saldo(ganancia)
    registro.agregar_historial("Hi-Lo", (ganancia - apuesta))