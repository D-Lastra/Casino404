import registro
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

console = Console()

def calcular_stats():
    historial = registro.obtener_historial()
    if not historial:
        return None
    
    stats = {}
    for entrada in historial:
        juego = entrada["juego"]
        cantidad = entrada["cantidad"]
        if juego not in stats:
            stats[juego] = {"victorias": 0, "derrotas": 0, "neto": 0}
        if cantidad > 0:
            stats[juego]["victorias"] += 1
        else:
            stats[juego]["derrotas"] += 1
        stats[juego]["neto"] += cantidad
    return stats, historial

def grafica_saldo(historial):
    saldo_inicial = registro.obtener_saldo()
    movimientos = [entrada["cantidad"] for entrada in historial]
    
    saldos = []
    acumulado = saldo_inicial
    for m in reversed(movimientos):
        acumulado -= m
    punto = acumulado
    saldos.append(punto)
    for m in movimientos:
        punto += m
        saldos.append(punto)

    maximo = max(saldos)
    minimo = min(saldos)
    rango = maximo - minimo if maximo != minimo else 1
    altura = 8
    ancho = min(len(saldos), 40)
    saldos_muestra = saldos[-ancho:]

    console.print(Panel("📈 Flujo del Saldo", style="bold cyan"))
    
    for nivel in range(altura, 0, -1):
        umbral = minimo + (rango * nivel / altura)
        linea = f"{int(umbral):6} │ "
        for s in saldos_muestra:
            if s >= umbral:
                linea += "[bold green]█[/bold green]"
            else:
                linea += " "
        console.print(linea)
    
    console.print(f"{'':7}└{'─' * len(saldos_muestra)}")
    console.print(f"[dim]{'':8}Inicio{' ' * (len(saldos_muestra) - 12)}Ahora[/dim]")

def mostrar_estadisticas():
    resultado = calcular_stats()
    if not resultado:
        console.print("[yellow]No hay historial para mostrar estadísticas.[/yellow]")
        input("\nPresiona Enter para continuar...")
        return
    
    stats, historial = resultado

    # Tabla por juego
    tabla = Table(title="📊 Estadísticas por Juego", box=box.ROUNDED)
    tabla.add_column("Juego", style="cyan")
    tabla.add_column("Victorias", justify="center", style="green")
    tabla.add_column("Derrotas", justify="center", style="red")
    tabla.add_column("% Victoria", justify="center")
    tabla.add_column("Neto", justify="right")

    total_v = 0
    total_d = 0
    for juego, data in stats.items():
        v = data["victorias"]
        d = data["derrotas"]
        total = v + d
        pct = f"{(v/total*100):.1f}%" if total > 0 else "N/A"
        neto = data["neto"]
        color = "green" if neto > 0 else "red"
        total_v += v
        total_d += d
        tabla.add_row(juego, str(v), str(d), pct, f"[{color}]{neto:+}[/{color}]")

    total = total_v + total_d
    pct_global = f"{(total_v/total*100):.1f}%" if total > 0 else "N/A"
    tabla.add_section()
    tabla.add_row("[bold]TOTAL[/bold]", f"[bold]{total_v}[/bold]", f"[bold]{total_d}[/bold]", f"[bold]{pct_global}[/bold]", "")
    console.print(tabla)

    # Mejor y peor juego
    mejor = max(stats.items(), key=lambda x: x[1]["neto"])
    peor = min(stats.items(), key=lambda x: x[1]["neto"])
    console.print(f"\n🏆 Juego más rentable: [bold green]{mejor[0]}[/bold green] ({mejor[1]['neto']:+} monedas)")
    console.print(f"💸 Juego menos rentable: [bold red]{peor[0]}[/bold red] ({peor[1]['neto']:+} monedas)")
    console.print(f"💰 Saldo actual: [bold yellow]{registro.obtener_saldo()}[/bold yellow] monedas\n")

    grafica_saldo(historial)
    input("\nPresiona Enter para continuar...")