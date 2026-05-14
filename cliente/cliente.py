# cliente.py
# Orquesta el inicio del cliente: hilo receptor + bucle emisor

import threading
from conexion import conectar_cliente
from receptor import recibir_mensajes
from emisor import enviar_mensajes


def iniciar_cliente():
    nombre = input("Username: ")

    # Estado compartido entre hilos (evita variables globales)
    estado = {
        "socket": None,
        "cerrando": False,
    }

    # Conexión inicial
    conectar_cliente(estado)

    # Hilo receptor (daemon: muere si el hilo principal termina)
    hilo_receptor = threading.Thread(
        target=recibir_mensajes,
        args=(estado,),
        daemon=True,
    )
    hilo_receptor.start()

    # Bucle emisor en el hilo principal
    enviar_mensajes(estado, nombre)

    # Espera a que el receptor termine limpiamente
    hilo_receptor.join(timeout=1)
