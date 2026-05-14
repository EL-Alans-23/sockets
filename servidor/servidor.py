import socket
from configuracion import HOST, PUERTO
from gestor_clientes import aceptar_clientes


def iniciar_servidor():
    try:
        socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket_servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Ignora el TimeWait del SO
        socket_servidor.bind((HOST, PUERTO))
        socket_servidor.listen()
        socket_servidor.setblocking(False)  # Si no hay nada, lanza excepción (no bloquea)
        print(f"[SISTEMA] Servidor configurado y en modo escucha \nIP: {HOST} \nPUERTO: {PUERTO}")
        aceptar_clientes(socket_servidor)
    except OSError as e:
        print(f"Error al configurar servidor: {e}")
        exit(1)
