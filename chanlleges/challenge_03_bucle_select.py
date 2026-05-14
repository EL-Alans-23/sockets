# ============================================================
#  CHALLENGE 3 — Bucle principal con select()
#  Nivel: Medium | Categoría: Servidor
# ============================================================
#
#  OBJETIVO:
#  Implementar bucle_servidor() para que use select.select()
#  y decida correctamente qué hacer con cada socket listo.
#
#  FUNCIONES A COMPLETAR:
#    → bucle_servidor()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → setup_servidor()
#    → aceptar_cliente()
#    → manejar_cliente()
#    → desconectar()
# ============================================================

import socket
import select

HOST   = "127.0.0.1"
PUERTO = 6869
BUFFER = 1024


def bucle_servidor(socket_servidor):
    """
    Bucle principal del servidor. Usa select para monitorear
    todos los sockets activos sin crear hilos adicionales.

    # PSEUDOCODIGO:
    #
    # 1. Crear lista de sockets iniciada con [socket_servidor]
    #
    # 2. Imprimir "[SISTEMA] Servidor en escucha..."
    #
    # 3. Iniciar un bucle infinito con try / except KeyboardInterrupt:
    #
    #    3.1. Llamar a select.select(sockets, [], [])
    #             → devuelve (listos_para_leer, [], [])
    #             → bloquea hasta que al menos un socket tiene datos
    #
    #    3.2. Recorrer cada socket en la lista de listos:
    #
    #         SI socket == socket_servidor:
    #             → aceptar_cliente(socket_servidor, sockets)
    #               (es una conexión nueva entrante)
    #
    #         SINO:
    #             → manejar_cliente(socket, socket_servidor, sockets)
    #               (es un mensaje de un cliente ya conectado)
    #
    # 4. En el except KeyboardInterrupt:
    #       imprimir "[SISTEMA] Cerrando servidor..."
    #
    # 5. En el finally:
    #       cerrar todos los sockets de la lista con un for
    """
    sockets = [socket_servidor]
    try:    
        while True:
                print("[SISTEMA] Servidor en escucha...")
                listos,_,_ = select.select(sockets,[],[])
                for socket in listos:
                    if socket == socket_servidor:
                        aceptar_cliente(socket_servidor,sockets)
                    else:
                        manejar_cliente(socket,socket_servidor,sockets)
            
    except KeyboardInterrupt:
            print("\n[SISTEMA] Cerrando servidor...")
    
    finally:
        for socket in sockets:
            socket.close()

# ── Ya implementado ──────────────────────────────────────────
def setup_servidor(host, puerto):
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((host, puerto))
    srv.listen()
    srv.setblocking(False)
    print(f"[SISTEMA] Servidor configurado en {host}:{puerto}")
    return srv


def desconectar(sock, sockets):
    if sock in sockets:
        sockets.remove(sock)
    try:
        sock.close()
    except Exception:
        pass
    print("[SERVER] Cliente desconectado")


def aceptar_cliente(socket_servidor, sockets):
    try:
        socket_cliente, direccion = socket_servidor.accept()
        socket_cliente.setblocking(False)
        sockets.append(socket_cliente)
        print(f"[SERVER] Nueva conexión: {direccion[0]}:{direccion[1]}")
    except Exception as e:
        print(f"Error al aceptar: {e}")


def manejar_cliente(socket_cliente, socket_servidor, sockets):
    try:
        mensaje = socket_cliente.recv(BUFFER)
        if not mensaje:
            desconectar(socket_cliente, sockets)
            return
        print(f"[LOG] {mensaje.decode('utf-8').strip()}")
        # broadcast simplificado
        for s in sockets:
            if s != socket_cliente and s != socket_servidor:
                try:
                    s.send(mensaje)
                except Exception:
                    desconectar(s, sockets)
    except Exception:
        desconectar(socket_cliente, sockets)


if __name__ == "__main__":
    servidor = setup_servidor(HOST, PUERTO)
    bucle_servidor(servidor)
