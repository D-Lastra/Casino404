import random
import registro
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich import box
import time

console = Console()

rojos = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
negros = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
verde = [0, "00"]
numeros = {num: "rojo" if num in rojos else "negro" if num in negros else "verde" for num in list(rojos) + list(negros) + list(verde)}

def girar_ruleta():
    numero = random.choice(list(numeros.keys()))
    color = numeros[numero]
    return numero, color

def mostrar_apuestas(apuesta):
    if not apuesta:
        console.print("[yellow]No hay apuestas registradas.[/yellow]")
        return
    tabla = Table(title="Apuestas actuales", box=box.ROUNDED)
    tabla.add_column("#", style="cyan", width=4)
    tabla.add_column("Tipo", style="magenta")
    tabla.add_column("Elección", style="white")
    tabla.add_column("Cantidad", justify="right", style="green")
    for idx, entrada in enumerate(apuesta, 1):
        tabla.add_row(str(idx), entrada['tipo'], str(entrada['eleccion']), f"{entrada['cantidad']} monedas")
    console.print(tabla)
    console.print(f"Total apostado: [bold green]{sum(e['cantidad'] for e in apuesta)}[/bold green] monedas")

def apostar():
    saldo = registro.obtener_saldo()
    apuesta = []
    while True:
        console.print(Panel("🎡 Mesa de Apuestas", style="bold cyan"))
        console.print(f"💰 Saldo disponible: [bold green]{saldo}[/bold green] monedas\n")
        console.print("[bold cyan]1.[/bold cyan] Número exacto (35:1)")
        console.print("[bold cyan]2.[/bold cyan] Color (1:1)")
        console.print("[bold cyan]3.[/bold cyan] Par/Impar (1:1)")
        console.print("[bold cyan]4.[/bold cyan] Docena (2:1)")
        console.print("[bold cyan]5.[/bold cyan] Mitad (1:1)")
        console.print("[bold cyan]6.[/bold cyan] Ver apuestas actuales")
        console.print("[bold cyan]7.[/bold cyan] ¡Girar!\n")

        opcion = Prompt.ask("Selecciona", choices=["1","2","3","4","5","6","7"])

        if opcion == "1":
            while True:
                eleccion = IntPrompt.ask("¿A qué número? (0-36)")
                if eleccion not in numeros:
                    console.print("[red]Número inválido.[/red]")
                else:
                    break
            cantidad = IntPrompt.ask("¿Cuánto apuestas?")
            apuesta.append({"tipo": "número", "eleccion": eleccion, "cantidad": cantidad})

        elif opcion == "2":
            eleccion = Prompt.ask("¿A qué color?", choices=["rojo", "negro"])
            cantidad = IntPrompt.ask("¿Cuánto apuestas?")
            apuesta.append({"tipo": "color", "eleccion": eleccion, "cantidad": cantidad})

        elif opcion == "3":
            eleccion = Prompt.ask("¿Par o impar?", choices=["par", "impar"])
            cantidad = IntPrompt.ask("¿Cuánto apuestas?")
            apuesta.append({"tipo": "par/impar", "eleccion": eleccion, "cantidad": cantidad})

        elif opcion == "4":
            eleccion = Prompt.ask("¿Qué docena? (1=1-12, 2=13-24, 3=25-36)", choices=["1","2","3"])
            cantidad = IntPrompt.ask("¿Cuánto apuestas?")
            apuesta.append({"tipo": "docena", "eleccion": eleccion, "cantidad": cantidad})

        elif opcion == "5":
            eleccion = Prompt.ask("¿Qué mitad? (1=1-18, 2=19-36)", choices=["1","2"])
            cantidad = IntPrompt.ask("¿Cuánto apuestas?")
            apuesta.append({"tipo": "mitad", "eleccion": eleccion, "cantidad": cantidad})

        elif opcion == "6":
            mostrar_apuestas(apuesta)
            continue

        elif opcion == "7":
            if not apuesta:
                console.print("[red]Debes hacer al menos una apuesta antes de girar.[/red]")
                continue
            return apuesta

        total_apostado = sum(e["cantidad"] for e in apuesta)
        if total_apostado > saldo:
            console.print(f"[red]Saldo insuficiente. Tu saldo es {saldo} monedas.[/red]")
            apuesta.pop()

def calcular_ganancias(apuesta, resultado):
    numero, color = resultado
    ganancias = 0
    for entrada in apuesta:
        if entrada["tipo"] == "número":
            if numero != 0 and numero != "00":
                if entrada["eleccion"] == numero:
                    ganancias += entrada["cantidad"] * 36
            else:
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
            if numero != 0 and numero != "00":
                if (entrada["eleccion"] == "1" and 1 <= numero <= 12) or (entrada["eleccion"] == "2" and 13 <= numero <= 24) or (entrada["eleccion"] == "3" and 25 <= numero <= 36):
                    ganancias += entrada["cantidad"] * 3
        elif entrada["tipo"] == "mitad":
            if numero != 0 and numero != "00":
                if (entrada["eleccion"] == "1" and 1 <= numero <= 18) or (entrada["eleccion"] == "2" and 19 <= numero <= 36):
                    ganancias += entrada["cantidad"] * 2
    return ganancias

def jugar():
    console.print(Panel("🎡 Bienvenido a la Ruleta", style="bold yellow"))
    apuesta = apostar()
    total_apostado = sum(e["cantidad"] for e in apuesta)
    registro.actualizar_saldo(-total_apostado)

    console.print("\n[bold]La ruleta está girando...[/bold]", end=" ")
    for _ in range(5):
        time.sleep(0.3)
        console.print("🎡", end=" ")
    console.print()

    resultado = girar_ruleta()
    numero, color = resultado
    colores_rich = {"rojo": "bold red", "negro": "bold white", "verde": "bold green"}
    console.print(f"\n🎯 Resultado: [{colores_rich[color]}]{numero} ({color})[/{colores_rich[color]}]\n")

    ganancias = calcular_ganancias(apuesta, resultado)

    if ganancias > 0:
        console.print(Panel(f"🏆 ¡Ganaste [bold green]{ganancias}[/bold green] monedas!", style="green"))
        registro.actualizar_saldo(ganancias)
    else:
        console.print(Panel("😔 Sin suerte esta vez.", style="red"))

    registro.agregar_historial("Ruleta", ganancias - total_apostado)
    input("\nPresiona Enter para volver al menú...")