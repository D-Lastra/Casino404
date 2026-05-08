import random
import registro

def multiplicador(grid, minas, destapada):
    x = 1
    for i in range(destapada):
        P = (grid - minas - i)/(grid - i)
        if P > 0:
            x = x * P       
    return (1/x) * 0.85

def crear_grid():
    print("Selecciona el tamaño del grid:")
    x = int(input("Número de filas: "))
    y = int(input("Número de columnas: "))
    tablero = [[0 for _ in range(y)] for _ in range(x)]
    cordenadas = []
    for i in range(x):
        for j in range(y):
            cordenadas.append((i, j))
    print("Selecciona el número de minas:")
    minas = int(input())
    while minas >= (x * y)-1:
        print("El número de minas debe ser menor que el número total de casillas. Por favor, ingresa un número válido.")
        minas = int(input())
    minas_pos = random.sample(cordenadas, minas)
    for i, j in minas_pos:
        tablero[i][j] = -1
    return tablero

def enseñar_grid(tablero, revelar=False):
    for i in range(len(tablero)):
        for j in range(len(tablero[0])):
            if tablero[i][j] == 1:
                    print("[✓]", end=" ")
            elif tablero[i][j] == -1:
                    if revelar:
                        print("[*]", end=" ")
                    else:
                        print("[ ]", end=" ")
            else:
                    print("[ ]", end=" ")
        print()
        
def destapar(tablero, x, y):
    if tablero[x][y] == -1:
        return False
    else:
        tablero[x][y] = 1
        return True
    
def jugar(apuesta):
    ganancias = 0
    registro.actualizar_saldo(-apuesta)
    tablero = crear_grid()
    destapada = 0
    total_casillas = len(tablero) * len(tablero[0])
    total_minas = sum(row.count(-1) for row in tablero)
    while True:
        enseñar_grid(tablero)
        print(f"Ganancias actuales: {ganancias} monedas")
        print("Ingresa las coordenadas para destapar (fila columna):")
        try:
            x, y = map(int, input().split())
            if x < 0 or x >= len(tablero) or y < 0 or y >= len(tablero[0]):
                print("Coordenadas fuera de rango. Por favor, ingresa coordenadas válidas.")
                continue
        except ValueError:
            print("Entrada inválida. Por favor, ingresa las coordenadas en el formato 'fila columna'.")
            continue
        
        if not destapar(tablero, x, y):
            enseñar_grid(tablero, revelar=True)
            print("¡Has perdido! Has destapado una mina.")
            registro.agregar_historial("Buscaminas", -apuesta)
            break
        else:
            destapada += 1
            ganancias = int(apuesta * multiplicador(total_casillas, total_minas, destapada))
            print(f"¡Has ganado {ganancias} monedas! Continúa destapando o escribe 'salir' para cobrar tus ganancias.")
            
            if destapada == (total_casillas - total_minas):
                enseñar_grid(tablero, revelar=True)
                print("¡Felicidades! Has destapado todas las casillas sin minas. Has ganado el juego.")
                registro.actualizar_saldo(ganancias)
                registro.agregar_historial("Buscaminas", ganancias)
                break
            
            comando = input()
            if comando.lower() == 'salir':
                enseñar_grid(tablero, revelar=True)
                registro.actualizar_saldo(ganancias)
                registro.agregar_historial("Buscaminas", ganancias)
                print(f"Has decidido salir con un total de {registro.obtener_saldo()} monedas.")
                break