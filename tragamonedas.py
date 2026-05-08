import random
import registro

def girar_tragamonedas():
    simbolos = ['🍒', '🍋', '🍇', '⭐', '🔔']
    resultado = [random.choice(simbolos) for _ in range(3)]
    return resultado

def verificar_resultado(resultado, apuesta):
    if resultado[0] == resultado[1] == resultado[2]:
        return apuesta * 10
    elif resultado[0] == resultado[1] or resultado[1] == resultado[2] or resultado[0] == resultado[2]:
        return apuesta * 3
    else:
        return -apuesta
    
def jugar(apuesta):
    saldo = registro.obtener_saldo()
    resultado = girar_tragamonedas()
    print("Resultado:", " ".join(resultado))
    ganancia = verificar_resultado(resultado, apuesta)
    saldo += ganancia
    registro.actualizar_saldo(ganancia)
    registro.agregar_historial("Tragamonedas", ganancia)
    if ganancia > 0:
        print(f"¡Felicidades! Has ganado {ganancia} monedas.")
    else:
        print("vuelve a intentarlo.")
    
