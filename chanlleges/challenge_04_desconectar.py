# ============================================================
#  CHALLENGE 4 — Desconectar cliente y limpiar la lista
#  Nivel: Medium | Categoría: Mensajes
# ============================================================
#
#  OBJETIVO:
#  Implementar desconectar() y manejar_cliente() para que el
#  servidor detecte correctamente cuando un cliente se fue y
#  limpie sus recursos.
#
#  FUNCIONES A COMPLETAR:
#    → desconectar()       ← ESTA ES LA TUYA
#    → manejar_cliente()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → setup_servidor()
#    → aceptar_cliente()
#    → ejecutar_test()
# ============================================================

import socket
import select
import threading
import time

HOST   = "127.0.0.1"
PUERTO = 6869
BUFFER = 1024


def desconectar(socket_cliente, sockets):
    """
    Elimina el socket de la lista y lo cierra.

    Parámetros:
        socket_cliente : el socket a eliminar
        sockets        : lista de sockets activos

    # PSEUDOCODIGO:
    #
    # 1. Verificar si socket_cliente está en la lista sockets
    #       SI está → eliminarlo con sockets.remove()
    #
    # 2. Intentar cerrar el socket con try/except
    #       socket_cliente.close()
    #       En el except → pasar (el socket puede ya estar cerrado)
    #
    # 3. Imprimir "[SERVER] Cliente desconectado"
    """
    if socket_cliente in sockets:
        sockets.remove(socket_cliente)
    try:
        socket_cliente.close()
    except:
        pass
    print("[SERVER] Cliente desconectado")


def manejar_cliente(socket_cliente, socket_servidor, sockets):
    """
    Recibe el mensaje de un cliente. Si llega vacío o hay error,
    llama a desconectar().

    # PSEUDOCODIGO:
    #
    # 1. Dentro de un try/except general:
    #
    #    1.1. Recibir datos con socket_cliente.recv(BUFFER)
    #             → guardar en variable 'mensaje'
    #
    #    1.2. SI mensaje está vacío (b''):
    #             → significa que el cliente cerró la conexión
    #             → llamar a desconectar(socket_cliente, sockets)
    #             → retornar (no hay nada más que hacer)
    #
    #    1.3. SI mensaje tiene contenido:
    #             → decodificar e imprimir con [LOG]
    #             → (el broadcast se maneja en otro challenge)
    #
    # 2. En el except:
    #       → llamar a desconectar(socket_cliente, sockets)
    """
    try:
        mensaje = socket_cliente.recv(BUFFER)
        if not mensaje:
            desconectar(socket_cliente,sockets)
            return
        try:
            print(f"[LOG] {mensaje.decode('utf-8').strip()}")
        except Exception:
            print(f"[LOG] Mensaje recibido en formato no utf-8")
    except:
        desconectar(socket_cliente,sockets)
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
    print(f"[SERVER] Cliente conectado: {direccion[0]}:{direccion[1]}")
    return socket_cliente


def ejecutar_test():
    servidor = setup_servidor(HOST, PUERTO)
    sockets  = [servidor]

    def cliente_simulado():
        time.sleep(0.3)
        c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        c.connect((HOST, PUERTO))
        time.sleep(0.3)
        c.send("Hola servidor".encode())
        time.sleep(0.3)
        c.close()   # Simula desconexión

    threading.Thread(target=cliente_simulado, daemon=True).start()

    # Aceptar cliente
    listos, _, _ = select.select(sockets, [], [], 3)
    if servidor in listos:
        cli = aceptar_cliente(servidor, sockets)

    time.sleep(0.4)

    # Recibir mensaje
    listos, _, _ = select.select(sockets, [], [], 2)
    for s in listos:
        if s != servidor:
            manejar_cliente(s, servidor, sockets)

    time.sleep(0.5)

    # Detectar desconexión
    listos, _, _ = select.select(sockets, [], [], 2)
    for s in listos:
        if s != servidor:
            print("[TEST] Detectando desconexión...")
            manejar_cliente(s, servidor, sockets)

    if len(sockets) == 1:
        print("[TEST] CORRECTO: el cliente fue removido de la lista.")
    else:
        print("[TEST] El cliente sigue en la lista. Revisá desconectar().")

    servidor.close()


if __name__ == "__main__":
    ejecutar_test()
