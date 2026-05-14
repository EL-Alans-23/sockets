# receptor.py
# Hilo secundario: recibe mensajes entrantes del servidor con reconexión automática

import time
from configuracion import BUFFER, DELAY
from conexion import conectar_cliente, desconectar_cliente


def recibir_mensajes(estado):
    """
    Escucha mensajes del servidor en bucle.
    'estado' es un dict compartido con las claves:
        - 'socket': socket activo o None
        - 'cerrando': True cuando el usuario quiere salir
    """
    while True:
        if estado["cerrando"]:
            break

        if estado["socket"] is None:
            conectar_cliente(estado)
            continue

        try:
            mensaje = estado["socket"].recv(BUFFER)
            if not mensaje:
                raise ConnectionError
            print(f"\n{mensaje.decode('utf-8')}")
        except (ConnectionError, OSError):
            if estado["cerrando"]:
                break
            print("[SISTEMA] Se perdió la conexión con el servidor")
            desconectar_cliente(estado)
            time.sleep(DELAY)
