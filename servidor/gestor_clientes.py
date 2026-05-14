import select
from configuracion import BUFFER
from broadcast import broadcast


def desconectar(socket_cliente, sockets):
    """Elimina al cliente de la lista y cierra su socket."""
    if socket_cliente in sockets:
        sockets.remove(socket_cliente)
    try:
        socket_cliente.close()
    except Exception:
        pass
    print("[SERVER] Cliente desconectado")


def aceptar_cliente(socket_servidor, sockets):
    """Acepta una nueva conexión entrante y la agrega a la lista."""
    try:
        socket_cliente, direccion = socket_servidor.accept()
        socket_cliente.setblocking(False)
        sockets.append(socket_cliente)
        print(f"[SERVER] Nueva conexión: {direccion[0]}:{direccion[1]}")
    except Exception as e:
        print(f"Error al aceptar conexión: {e}")


def manejar_cliente(socket_cliente, socket_servidor, sockets):
    """Recibe el mensaje del cliente y lo retransmite, o lo desconecta si no hay datos."""
    try:
        mensaje = socket_cliente.recv(BUFFER)
        if not mensaje:
            desconectar(socket_cliente, sockets)
            return

        try:
            print(f"[LOG] {mensaje.decode('utf-8').strip()}")
        except Exception:
            print("[LOG] Mensaje recibido (formato no UTF-8)")

        broadcast(mensaje, socket_cliente, socket_servidor, sockets)

    except Exception:
        desconectar(socket_cliente, sockets)


def aceptar_clientes(socket_servidor):
    """Bucle principal del servidor usando select para I/O no bloqueante."""
    sockets = [socket_servidor]
    print("[SISTEMA] El protocolo de comunicación se ha instanciado")

    try:
        while True:
            listos, _, _ = select.select(sockets, [], [])
            for socket in listos:
                if socket == socket_servidor:
                    aceptar_cliente(socket_servidor, sockets)
                else:
                    manejar_cliente(socket, socket_servidor, sockets)

    except KeyboardInterrupt:
        print("\n[SISTEMA] Apagando el servidor de forma manual")
    finally:
        for socket in sockets:
            socket.close()
