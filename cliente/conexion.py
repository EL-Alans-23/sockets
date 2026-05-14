# conexion.py
# Funciones de conexión y desconexión del socket cliente

import socket
import time
from configuracion import HOST, PUERTO, DELAY


def conectar_cliente(estado):
    """Intenta establecer conexión con el servidor. Reintenta si falla."""
    while estado["socket"] is None and not estado["cerrando"]:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((HOST, PUERTO))
            estado["socket"] = sock
            print(f"[SISTEMA] Conectado al servidor \nIP: {HOST} \nPUERTO: {PUERTO}")
            return
        except ConnectionRefusedError:
            print(f"[SISTEMA] No se pudo conectar. Reintentando en {DELAY} segundos...")
            time.sleep(DELAY)
        except OSError:
            if not estado["cerrando"]:
                print(f"[SISTEMA] Error de red. Reintentando en {DELAY} segundos...")
                time.sleep(DELAY)


def desconectar_cliente(estado):
    """Cierra el socket actual y lo marca como None."""
    if estado["socket"] is not None:
        try:
            estado["socket"].close()
        except OSError:
            pass
        estado["socket"] = None
