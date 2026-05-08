import random
import registro
from rich.console import Console
from rich.panel import Panel
import time

console = Console()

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
    console.print(Panel("🎰 Tragamonedas", style="bold yellow"))
    
    console.print("\n[bold]Girando...[/bold]", end=" ")
    for _ in range(3):
        time.sleep(0.4)
        console.print("🎰", end=" ")
    console.print()

    resultado = girar_tragamonedas()
    console.print(f"\n[bold magenta]{'  '.join(resultado)}[/bold magenta]\n")

    ganancia = verificar_resultado(resultado, apuesta)

    if resultado[0] == resultado[1] == resultado[2]:
        console.print(Panel(f"🏆 ¡JACKPOT! Ganaste [bold green]{ganancia}[/bold green] monedas.", style="bold green"))
    elif ganancia > 0:
        console.print(Panel(f"✨ ¡Dos iguales! Ganaste [bold green]{ganancia}[/bold green] monedas.", style="green"))
    else:
        console.print(Panel(f"😔 Sin suerte. Perdiste [bold red]{apuesta}[/bold red] monedas.", style="red"))

    registro.actualizar_saldo(ganancia)
    registro.agregar_historial("Tragamonedas", ganancia)
    input("\nPresiona Enter para volver al menú...")