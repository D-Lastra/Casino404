import random
import registro
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

def generar_carta():
    palos = ['Corazones', 'Diamantes', 'Tréboles', 'Picas']
    valores = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14, 'Joker': 15}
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
    ronda = 1
    carta = generar_carta()
    ganancia = 0

    console.print(Panel("🃏 Bienvenido a Hi-Lo", style="bold cyan"))

    while True:
        x = obtener_x(ronda)
        console.print(f"\n[bold yellow]Ronda {ronda}[/bold yellow] — Multiplicador: [bold green]{x}x[/bold green]")
        console.print(f"Carta actual: [bold magenta]{carta[0]}[/bold magenta]")
        console.print(f"Ganancia potencial: [bold green]{apuesta * x}[/bold green] monedas")

        if ronda > 1:
            continuar = Prompt.ask("¿Quieres seguir jugando?", choices=["si", "no"])
            if continuar == "no":
                break

        eleccion = Prompt.ask("¿La próxima carta será?", choices=["mayor", "menor"])
        carta_2 = generar_carta()
        console.print(f"Siguiente carta: [bold magenta]{carta_2[0]}[/bold magenta]")

        if carta_2[0] == 'Joker':
            console.print(Panel("💀 ¡Joker! Has perdido automáticamente.", style="bold red"))
            ganancia = 0
            break

        if carta_2[1] == carta[1]:
            console.print("[yellow]¡Empate! Continúa jugando.[/yellow]")
            carta = carta_2
            continue

        if (eleccion == 'mayor' and carta_2[1] > carta[1]) or (eleccion == 'menor' and carta_2[1] < carta[1]):
            ganancia = apuesta * x
            console.print(f"[bold green]¡Correcto! Ganancia actual: {ganancia} monedas[/bold green]")
            carta = carta_2
            ronda += 1
        else:
            console.print(Panel("💸 ¡Incorrecto! Has perdido.", style="bold red"))
            ganancia = 0
            break

    if ganancia > 0:
        console.print(Panel(f"🏆 Juego terminado. Ganaste [bold green]{ganancia - apuesta}[/bold green] monedas netas.", style="green"))
    else:
        console.print(Panel(f"😔 Juego terminado. Perdiste [bold red]{apuesta}[/bold red] monedas.", style="red"))

    registro.actualizar_saldo(ganancia)
    registro.agregar_historial("Hi-Lo", ganancia - apuesta)
    input("\nPresiona Enter para volver al menú...")