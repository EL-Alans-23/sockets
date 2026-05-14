def broadcast(mensaje, socket_emisor, socket_servidor, sockets):
    """Envía el mensaje a todos los clientes excepto al emisor y al servidor."""
    for socket in sockets:
        if socket != socket_emisor and socket != socket_servidor:
            try:
                socket.send(mensaje)
            except Exception:
                pass  # La desconexión se maneja en gestor_clientes
