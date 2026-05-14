# ============================================================
#  CHALLENGE 1 — Crear y configurar el socket del servidor
#  Nivel: Easy | Categoría: Servidor
# ============================================================
#
#  OBJETIVO:
#  Implementar setup_servidor() para que cree el socket TCP,
#  lo configure correctamente y lo deje listo para aceptar
#  conexiones.
#
#  FUNCIONES A COMPLETAR:
#    → setup_servidor()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → iniciar()
# ============================================================

import socket

HOST  = "127.0.0.1"
PUERTO = 6869


def setup_servidor(host, puerto):
    """
    Crea y configura el socket del servidor.

    # PSEUDOCODIGO:
    #
    # 1. Crear un socket TCP/IPv4
    #       socket.socket( familia_IPv4 , tipo_TCP )

    # 2. Evitar el error "Address already in use" al reiniciar
    #       socket_servidor.setsockopt( nivel_socket , opcion_reusar , activar )
    #
    # 3. Asociar el socket a la IP y puerto recibidos
    #       socket_servidor.bind( (host, puerto) )
    #
    # 4. Poner en modo escucha
    #       socket_servidor.listen()
    #
    # 5. Activar modo no bloqueante (para uso con select)
    #       socket_servidor.setblocking( False )
    #
    # 6. Imprimir confirmacion:
    #       "[SISTEMA] Servidor activo en {host}:{puerto}"
    #
    # 7. Retornar el socket configurado
    """
    sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    sock.bind((host,puerto))
    sock.listen()
    sock.setblocking(False)
    print(f"[SISTEMA] Servidor activo en {host}:{puerto}")
    return sock

# ── Ya implementado ──────────────────────────────────────────
def iniciar():
    servidor = setup_servidor(HOST, PUERTO)
    if servidor is None:
        print("[ERROR] setup_servidor() devolvió None. ¿Olvidaste el return?")
        return
    print("[TEST] Socket creado correctamente. Esperando conexiones...")
    try:
        servidor.settimeout(5)
        cliente, direccion = servidor.accept()
        print(f"[TEST] Cliente conectado desde {direccion}")
        cliente.close()
    except socket.timeout:
        print("[TEST] Ningún cliente conectó en 5s. El socket funciona correctamente.")
    finally:
        servidor.close()
        print("[TEST] Socket cerrado.")


if __name__ == "__main__":
    iniciar()
