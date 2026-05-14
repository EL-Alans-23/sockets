# ============================================================
#  CHALLENGE 5 — Broadcast a todos los clientes
#  Nivel: Medium | Categoría: Mensajes
# ============================================================
#
#  OBJETIVO:
#  Implementar broadcast() para que reenvíe un mensaje a todos
#  los sockets conectados, excepto al remitente y al servidor.
#
#  FUNCIONES A COMPLETAR:
#    → broadcast()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → setup_servidor()
#    → aceptar_cliente()
#    → desconectar()
#    → ejecutar_test()
# ============================================================

import socket
import select
import threading
import time

HOST   = "127.0.0.1"
PUERTO = 6869
BUFFER = 1024


def broadcast(mensaje, socket_emisor, socket_servidor, sockets):
    """
    Reenvía 'mensaje' a todos los sockets excepto al emisor y al servidor.

    Parámetros:
        mensaje        : bytes a enviar
        socket_emisor  : socket del cliente que envió el mensaje (excluir)
        socket_servidor: socket del servidor (excluir)
        sockets        : lista de todos los sockets activos

    # PSEUDOCODIGO:
    #
    # 1. Recorrer cada socket en la lista sockets:
    #
    #    1.1. SI socket NO es socket_emisor
    #         Y socket NO es socket_servidor:
    #
    #         1.1.1. Intentar enviar con try/except:
    #                    socket.send(mensaje)
    #                        → send() envía bytes tal cual
    #                        → el mensaje ya viene codificado
    #
    #         1.1.2. Si falla el send():
    #                    → llamar a desconectar(socket, sockets)
    #                      (el cliente se cayó sin avisar)
    """
    pass  # ← Borrar y escribir tu código acá


# ── Ya implementado ──────────────────────────────────────────
def setup_servidor(host, puerto):
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((host, puerto))
    srv.listen()
    srv.setblocking(False)
    return srv


def aceptar_cliente(socket_servidor, sockets):
    socket_cliente, direccion = socket_servidor.accept()
    socket_cliente.setblocking(False)
    sockets.append(socket_cliente)
    return socket_cliente


def desconectar(socket_cliente, sockets):
    if socket_cliente in sockets:
        sockets.remove(socket_cliente)
    try:
        socket_cliente.close()
    except Exception:
        pass


def ejecutar_test():
    servidor  = setup_servidor(HOST, PUERTO)
    sockets   = [servidor]
    recibidos = []

    def hacer_cliente(nombre, enviar=False, esperar=False):
        time.sleep(0.3)
        c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        c.connect((HOST, PUERTO))
        if enviar:
            time.sleep(0.5)
            c.send(f"{nombre}: hola a todos".encode())
        if esperar:
            time.sleep(0.8)
            try:
                c.settimeout(1)
                data = c.recv(BUFFER)
                recibidos.append((nombre, data.decode()))
            except Exception:
                pass
        time.sleep(0.2)
        c.close()

    threading.Thread(target=hacer_cliente, args=("Emisor", True, False), daemon=True).start()
    threading.Thread(target=hacer_cliente, args=("Receptor1", False, True), daemon=True).start()
    threading.Thread(target=hacer_cliente, args=("Receptor2", False, True), daemon=True).start()

    deadline = time.time() + 3
    emisor_sock = None
    while time.time() < deadline and len(sockets) < 4:
        listos, _, _ = select.select(sockets, [], [], 0.5)
        for s in listos:
            if s == servidor:
                aceptar_cliente(servidor, sockets)

    time.sleep(0.6)

    listos, _, _ = select.select(sockets, [], [], 1)
    for s in listos:
        if s != servidor:
            msg = s.recv(BUFFER)
            print(f"[TEST] Mensaje recibido del emisor: {msg.decode()}")
            broadcast(msg, s, servidor, sockets)
            emisor_sock = s
            break

    time.sleep(0.8)
    if len(recibidos) >= 1:
        print(f"[TEST] CORRECTO: {len(recibidos)} cliente(s) recibieron el broadcast.")
        for nombre, msg in recibidos:
            print(f"       {nombre} recibió: {msg}")
    else:
        print("[TEST] Ningún cliente recibió el mensaje. Revisá el broadcast().")

    for s in sockets:
        s.close()


if __name__ == "__main__":
    ejecutar_test()
