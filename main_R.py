import registro
import estadisticas
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich import box
from juegos_R import tragamonedas_R as tragamonedas
from juegos_R import hi_lo_R as Hi_Lo
from juegos_R import ruleta_R as ruleta
from juegos_R import buscaminas_R as buscaminas
from juegos_R import blackjack_R as blackjack

console = Console()

def mostrar_menu():
    console.clear()
    console.print(Panel.fit("🎰 Casino Virtual 🎰", style="bold yellow"))
    console.print(f"\n💰 Saldo actual: [bold green]{registro.obtener_saldo()}[/bold green] monedas\n")
    console.print("[bold cyan]1.[/bold cyan] Tragamonedas 🎰")
    console.print("[bold cyan]2.[/bold cyan] Hi-Lo 🃏")
    console.print("[bold cyan]3.[/bold cyan] Ruleta 🎡")
    console.print("[bold cyan]4.[/bold cyan] Buscaminas 💣")
    console.print("[bold cyan]5.[/bold cyan] Blackjack 🂠")
    console.print("[bold cyan]6.[/bold cyan] Ver Historial 📜")
    console.print("[bold cyan]7.[/bold cyan] 📊 Estadísticas")
    console.print("[bold cyan]8.[/bold cyan] Agregar Saldo 💵")
    console.print("[bold cyan]9.[/bold cyan] Borrar Historial 🗑️")
    console.print("[bold cyan]10.[/bold cyan] Salir 🚪\n")

def mostrar_historial():
    historial = registro.obtener_historial()
    if not historial:
        console.print("[yellow]No hay historial de juegos.[/yellow]")
        return
    tabla = Table(title="📜 Historial de Juegos", box=box.ROUNDED)
    tabla.add_column("Fecha", style="cyan")
    tabla.add_column("Juego", style="magenta")
    tabla.add_column("Resultado", justify="right")
    for entrada in historial:
        cantidad = entrada['cantidad']
        color = "green" if cantidad > 0 else "red"
        simbolo = "+" if cantidad > 0 else ""
        tabla.add_row(entrada['fecha'], entrada['juego'], f"[{color}]{simbolo}{cantidad}[/{color}]")
    console.print(tabla)

def pedir_apuesta():
    saldo = registro.obtener_saldo()
    apuesta = IntPrompt.ask(f"💵 Ingresa tu apuesta (saldo: {saldo})")
    if apuesta > saldo:
        console.print("[red]No tienes suficiente saldo.[/red]")
        return None
    return apuesta

registro.inicializar()

while True:
    mostrar_menu()
    opcion = Prompt.ask("Selecciona una opción", choices=["1","2","3","4","5","6","7","8","9","10"])
    
    if opcion == '1':
        while True:
            apuesta = pedir_apuesta()
            if apuesta: tragamonedas.jugar(apuesta)
            console.print("\n¿Quieres jugar otra ronda de Tragamonedas?")
            continuar = Prompt.ask("Selecciona una opción", choices=["sí", "no"])
            if continuar == "no":
                break
    elif opcion == '2':
        while True:
            apuesta = pedir_apuesta()
            if apuesta: Hi_Lo.jugar(apuesta)
            console.print("\n¿Quieres jugar otra ronda de Hi-Lo?")
            continuar = Prompt.ask("Selecciona una opción", choices=["sí", "no"])
            if continuar == "no":
                break
    elif opcion == '3':
        while True:
            ruleta.jugar()
            console.print("\n¿Quieres jugar otra ronda de Ruleta?")
            continuar = Prompt.ask("Selecciona una opción", choices=["sí", "no"])
            if continuar == "no":
                break
    elif opcion == '4':
        while True:
            apuesta = pedir_apuesta()
            if apuesta: buscaminas.jugar(apuesta)
            console.print("\n¿Quieres jugar otra ronda de Buscaminas?")
            continuar = Prompt.ask("Selecciona una opción", choices=["sí", "no"])
            if continuar == "no":
                break
    elif opcion == '5':
        while True:
            apuesta = pedir_apuesta()
            if apuesta: blackjack.jugar(apuesta)
            console.print("\n¿Quieres jugar otra mano de Blackjack?")
            continuar = Prompt.ask("Selecciona una opción", choices=["sí", "no"])
            if continuar == "no":
                break
    elif opcion == '6':
        mostrar_historial()
        input("\nPresiona Enter para continuar...")
    elif opcion == '7':
        estadisticas.mostrar_estadisticas()
    elif opcion == '8':
        cantidad = IntPrompt.ask("💵 ¿Cuánto saldo quieres agregar?")
        registro.actualizar_saldo(cantidad)
        console.print(f"[green]Saldo actualizado: {registro.obtener_saldo()} monedas[/green]")
        input("\nPresiona Enter para continuar...")
    elif opcion == '9':
        confirmacion = Prompt.ask("¿Seguro que quieres borrar el historial?", choices=["sí", "no"])
        if confirmacion == "sí":
            registro.borrar_historial()
            console.print("[green]Historial borrado.[/green]")
        input("\nPresiona Enter para continuar...")
    elif opcion == '10':
        console.print(Panel("¡Gracias por jugar! 🎰 ¡Hasta la próxima!", style="bold yellow"))
        break