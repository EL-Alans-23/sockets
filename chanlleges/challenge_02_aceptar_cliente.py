# ============================================================
#  CHALLENGE 2 — Aceptar clientes con accept()
#  Nivel: Easy | Categoría: Servidor
# ============================================================
#
#  OBJETIVO:
#  Implementar aceptar_cliente() para que procese correctamente
#  una conexión entrante y la agregue a la lista de sockets.
#
#  FUNCIONES A COMPLETAR:
#    → aceptar_cliente()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → setup_servidor()
#    → ejecutar_test()
# ============================================================

import socket
import select

HOST   = "127.0.0.1"
PUERTO = 6869


def aceptar_cliente(socket_servidor, sockets):
    """
    Acepta una conexión entrante y la agrega a la lista de sockets.

    Parámetros:
        socket_servidor : el socket principal del servidor
        sockets         : lista de sockets activos (se modifica en esta función)

    # PSEUDOCODIGO:
    #
    # 1. Aceptar la conexión entrante con try/except
    #       socket_cliente, direccion = socket_servidor.accept()
    #           → accept() devuelve (nuevo_socket, (ip, puerto))
    #
    # 2. Poner al socket_cliente en modo no bloqueante
    #       socket_cliente.setblocking( False )
    #
    # 3. Agregar socket_cliente a la lista de sockets activos
    #       sockets.append( socket_cliente )
    #
    # 4. Imprimir la IP y puerto del cliente
    #       "[SERVER] Nueva conexión: {ip}:{puerto}"
    #
    # En el except → imprimir el error
    """
    try:
        socket_cliente,direccion = socket_servidor.accept()
        socket_cliente.setblocking(False)
        sockets.append(socket_cliente)
        print(f"[SERVER] Nueva conexión: {direccion[0]}:{direccion[1]}")
    except Exception as e:
        print(f"Error al aceptar conexión: {e}")
        


# ── Ya implementado ──────────────────────────────────────────
def setup_servidor(host, puerto):
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((host, puerto))
    srv.listen()
    srv.setblocking(False)
    return srv


def ejecutar_test():
    import threading, time

    servidor = setup_servidor(HOST, PUERTO)
    sockets  = [servidor]

    def cliente_simulado():
        time.sleep(0.3)
        c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        c.connect((HOST, PUERTO))
        time.sleep(0.5)
        c.close()

    threading.Thread(target=cliente_simulado, daemon=True).start()

    print("[TEST] Esperando un cliente...")
    listos, _, _ = select.select(sockets, [], [], 3)
    if listos:
        aceptar_cliente(servidor, sockets)
        if len(sockets) == 2:
            print("[TEST] CORRECTO: el cliente fue agregado a la lista de sockets.")
        else:
            print("[TEST] La lista de sockets no se actualizó. Revisá el append().")
    else:
        print("[TEST] No llegó ninguna conexión.")

    for s in sockets:
        s.close()


if __name__ == "__main__":
    ejecutar_test()
