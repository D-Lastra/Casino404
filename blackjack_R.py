import random
import registro
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich import box

console = Console()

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

def mostrar_mano(nombre, mano, ocultar_segunda=False):
    tabla = Table(title=nombre, box=box.ROUNDED, show_header=False)
    tabla.add_column("Carta", style="magenta")
    for i, carta in enumerate(mano):
        if ocultar_segunda and i == 1:
            tabla.add_row("[dim]🂠 Carta oculta[/dim]")
        else:
            tabla.add_row(carta[0])
    if not ocultar_segunda:
        total = calcular_total(mano)
        color = "green" if total <= 21 else "red"
        tabla.add_row(f"[{color}]Total: {total}[/{color}]")
    console.print(tabla)

def jugar(apuesta):
    registro.actualizar_saldo(-apuesta)
    baraja = generar_baraja()
    mano_jugador = [reparto(baraja), reparto(baraja)]
    mano_dealer = [reparto(baraja), reparto(baraja)]

    console.print(Panel("🃏 Blackjack", style="bold yellow"))
    mostrar_mano("🎩 Dealer", mano_dealer, ocultar_segunda=True)
    mostrar_mano("🧑 Tu mano", mano_jugador)

    while True:
        total = calcular_total(mano_jugador)
        if total > 21:
            console.print(Panel(f"💥 ¡Te pasaste de 21! Perdiste [bold red]{apuesta}[/bold red] monedas.", style="red"))
            registro.agregar_historial("Blackjack", -apuesta)
            input("\nPresiona Enter para volver al menú...")
            return
        if total == 21:
            console.print("[bold green]¡21 exacto![/bold green]")
            break
        eleccion = Prompt.ask("\n¿Qué deseas hacer?", choices=["pedir", "plantarse"])
        if eleccion == "pedir":
            mano_jugador.append(reparto(baraja))
            mostrar_mano("🧑 Tu mano", mano_jugador)
        else:
            break

    console.print(Panel("🎩 Turno del Dealer", style="bold cyan"))
    mostrar_mano("🎩 Dealer", mano_dealer)
    while calcular_total(mano_dealer) < 17:
        mano_dealer.append(reparto(baraja))
        mostrar_mano("🎩 Dealer", mano_dealer)

    total_jugador = calcular_total(mano_jugador)
    total_dealer = calcular_total(mano_dealer)

    if total_dealer > 21:
        console.print(Panel(f"🏆 ¡El dealer se pasó! Ganaste [bold green]{apuesta}[/bold green] monedas.", style="green"))
        registro.actualizar_saldo(apuesta * 2)
        registro.agregar_historial("Blackjack", apuesta)
    elif total_jugador > total_dealer:
        console.print(Panel(f"🏆 ¡Ganaste! +[bold green]{apuesta}[/bold green] monedas.", style="green"))
        registro.actualizar_saldo(apuesta * 2)
        registro.agregar_historial("Blackjack", apuesta)
    elif total_dealer > total_jugador:
        console.print(Panel(f"😔 Perdiste [bold red]{apuesta}[/bold red] monedas.", style="red"))
        registro.agregar_historial("Blackjack", -apuesta)
    else:
        console.print(Panel("🤝 ¡Empate! Recuperas tu apuesta.", style="yellow"))
        registro.actualizar_saldo(apuesta)
        registro.agregar_historial("Blackjack", 0)

    input("\nPresiona Enter para continuar...")