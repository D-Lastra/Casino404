import os
import json
from datetime import datetime

def inicializar():
    if not os.path.exists('registro.json'):
        datos = {
            "saldo": 0,
            "historial": []
        }
        with open('registro.json', 'w') as f:
            json.dump(datos, f)

def obtener_saldo():
    with open('registro.json', 'r') as f:
        datos = json.load(f)
    return datos["saldo"]

def actualizar_saldo(cantidad):
    with open('registro.json', 'r') as f:
        datos = json.load(f)
    datos["saldo"] += cantidad
    with open('registro.json', 'w') as f:
        json.dump(datos, f)
        
def agregar_historial(juego, cantidad):
    with open('registro.json', 'r') as f:
        datos = json.load(f)
    entrada = {
        "juego": juego,
        "cantidad": cantidad,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    datos["historial"].append(entrada)
    with open('registro.json', 'w') as f:
        json.dump(datos, f, indent=4)
        
def obtener_historial():
    with open('registro.json', 'r') as f:
        datos = json.load(f)
    return datos["historial"]

def borrar_historial():
    with open('registro.json', 'r') as f:
        datos = json.load(f)
    datos["historial"] = []
    with open('registro.json', 'w') as f:
        json.dump(datos, f)