# emisor.py
# Hilo principal: lee inputs del usuario y los envía al servidor

from conexion import desconectar_cliente


def enviar_mensajes(estado, nombre):
    """
    Lee mensajes del usuario y los envía al servidor.
    Maneja KeyboardInterrupt para cerrar limpiamente.
    """
    while True:
        try:
            texto = input("Ingrese su mensaje: ")
            if estado["socket"] is None:
                print("[SISTEMA] Sin conexión activa")
                continue
            mensaje = f"{nombre}: {texto}".encode("utf-8")
            estado["socket"].sendall(mensaje)
        except OSError:
            if not estado["cerrando"]:
                print("[SISTEMA] Error al enviar el mensaje")
            desconectar_cliente(estado)
        except KeyboardInterrupt:
            print("[SISTEMA] Cliente desconectado manualmente")
            estado["cerrando"] = True
            desconectar_cliente(estado)
            break
