import random
import registro
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich import box
from rich.table import Table

console = Console()

def multiplicador(grid, minas, destapada):
    x = 1
    for i in range(destapada):
        P = (grid - minas - i)/(grid - i)
        if P > 0:
            x = x * P
    return (1/x) * 0.85

def crear_grid():
    console.print(Panel("💣 Configuración del Tablero", style="bold cyan"))
    x = IntPrompt.ask("Número de filas (4-6)")
    y = IntPrompt.ask("Número de columnas (4-6)")
    tablero = [[0 for _ in range(y)] for _ in range(x)]
    coordenadas = [(i, j) for i in range(x) for j in range(y)]
    total = x * y
    while True:
        minas = IntPrompt.ask(f"Número de minas (máximo {total - 1})")
        if minas < total:
            break
        console.print(f"[red]Debe ser menor que {total}.[/red]")
    minas_pos = random.sample(coordenadas, minas)
    for i, j in minas_pos:
        tablero[i][j] = -1
    return tablero

def enseñar_grid(tablero, revelar=False):
    filas = len(tablero)
    columnas = len(tablero[0])
    tabla = Table(show_header=True, box=box.SQUARE, padding=(0, 1))
    
    tabla.add_column(" ", justify="center", width=3, style="bold cyan")
    for j in range(columnas):
        tabla.add_column(str(j + 1), justify="center", width=3)
    
    for i in range(filas):
        fila = [f"[bold cyan]{i + 1}[/bold cyan]"]
        for j in range(columnas):
            if tablero[i][j] == 1:
                fila.append("[bold green]✓[/bold green]")
            elif tablero[i][j] == -1:
                if revelar:
                    fila.append("[bold red]💣[/bold red]")
                else:
                    fila.append("[white]·[/white]")
            else:
                fila.append("[white]·[/white]")
        tabla.add_row(*fila)
    console.print(tabla)

def destapar(tablero, x, y):
    if tablero[x][y] == -1:
        return False
    tablero[x][y] = 1
    return True

def jugar(apuesta):
    ganancias = 0
    registro.actualizar_saldo(-apuesta)
    tablero = crear_grid()
    destapada = 0
    total_casillas = len(tablero) * len(tablero[0])
    total_minas = sum(row.count(-1) for row in tablero)

    console.print(Panel("💣 ¡Buscaminas!", style="bold yellow"))
    console.print(f"Tablero: [cyan]{len(tablero)}x{len(tablero[0])}[/cyan] | Minas: [red]{total_minas}[/red] | Apuesta: [green]{apuesta}[/green]\n")

    while True:
        enseñar_grid(tablero)
        console.print(f"\n💰 Ganancia potencial: [bold green]{ganancias}[/bold green] monedas")
        console.print("[dim]Formato: fila columna (ej: 0 2) | escribe 'salir' para cobrar[/dim]")

        comando = input("\n> ").strip().lower()

        if comando == 'salir':
            if destapada == 0:
                console.print("[yellow]No has destapado ninguna casilla, no hay ganancias.[/yellow]")
                input("\nPresiona Enter para volver al menú...")
                return
            enseñar_grid(tablero, revelar=True)
            registro.actualizar_saldo(ganancias)
            registro.agregar_historial("Buscaminas", ganancias - apuesta)
            console.print(Panel(f"💰 Te retiras con [bold green]{ganancias}[/bold green] monedas.", style="green"))
            break

        try:
            x, y = map(int, comando.split())
            x -= 1
            y -= 1
            if x < 0 or x >= len(tablero) or y < 0 or y >= len(tablero[0]):
                console.print("[red]Coordenadas fuera de rango.[/red]")
                continue
        except ValueError:
            console.print("[red]Formato inválido. Usa: fila columna (ej: 0 2)[/red]")
            continue

        if tablero[x][y] == 1:
            console.print("[yellow]Esa casilla ya fue destapada.[/yellow]")
            continue

        if not destapar(tablero, x, y):
            enseñar_grid(tablero, revelar=True)
            console.print(Panel(f"💥 ¡MINA! Perdiste [bold red]{apuesta}[/bold red] monedas.", style="bold red"))
            registro.agregar_historial("Buscaminas", -apuesta)
            break
        else:
            destapada += 1
            ganancias = int(apuesta * multiplicador(total_casillas, total_minas, destapada))

            if destapada == (total_casillas - total_minas):
                enseñar_grid(tablero, revelar=True)
                console.print(Panel(f"🏆 ¡Limpiaste el tablero! Ganaste [bold green]{ganancias}[/bold green] monedas.", style="bold green"))
                registro.actualizar_saldo(ganancias)
                registro.agregar_historial("Buscaminas", ganancias - apuesta)
                break

    input("\nPresiona Enter para volver al menú...")