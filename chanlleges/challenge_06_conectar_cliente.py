# ============================================================
#  CHALLENGE 6 — Conectar el cliente al servidor
#  Nivel: Easy | Categoría: Cliente
# ============================================================
#
#  OBJETIVO:
#  Implementar conectar_cliente() para que intente conectarse
#  al servidor y reintente automáticamente si falla.
#
#  FUNCIONES A COMPLETAR:
#    → conectar_cliente()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → desconectar_cliente()
#    → ejecutar_test()
# ============================================================

import socket
import time

HOST   = "127.0.0.1"
PUERTO = 6869
BUFFER = 1024
DELAY  = 3


def conectar_cliente(estado):
    """
    Intenta conectarse al servidor. Si falla, reintenta cada DELAY segundos.
    Guarda el socket activo en estado['socket'].

    Parámetros:
        estado : dict con claves 'socket' (None o socket activo)
                 y 'cerrando' (bool)

    # PSEUDOCODIGO:
    #
    # Repetir MIENTRAS estado['socket'] es None
    #                  Y estado['cerrando'] es False:
    #
    #   1. Crear un socket TCP/IPv4 nuevo
    #          sock = socket.socket( familia_IPv4 , tipo_TCP )
    #          ⚠ Crear uno nuevo en cada intento porque un socket
    #            fallido no puede reutilizarse
    #
    #   2. Intentar conectar con try/except:
    #          sock.connect( (HOST, PUERTO) )
    #
    #      SI la conexión fue exitosa:
    #          → guardar sock en estado['socket']
    #          → imprimir "[SISTEMA] Conectado al servidor {HOST}:{PUERTO}"
    #          → retornar (salir de la función)
    #
    #      SI lanza ConnectionRefusedError:
    #          → imprimir "[SISTEMA] Servidor no disponible. Reintentando..."
    #          → esperar DELAY segundos con time.sleep(DELAY)
    #
    #      SI lanza OSError y estado['cerrando'] es False:
    #          → imprimir "[SISTEMA] Error de red. Reintentando..."
    #          → esperar DELAY segundos
    """
    pass  # ← Borrar y escribir tu código acá


# ── Ya implementado ──────────────────────────────────────────
def desconectar_cliente(estado):
    if estado["socket"] is not None:
        try:
            estado["socket"].close()
        except OSError:
            pass
        estado["socket"] = None


def ejecutar_test():
    estado = {"socket": None, "cerrando": False}

    # Test 1: servidor no disponible → debe reintentar (solo 1 vez en el test)
    print("[TEST 1] Intentando conectar sin servidor (esperá ~3s)...")
    import threading

    def forzar_cierre():
        time.sleep(3.5)
        estado["cerrando"] = True

    threading.Thread(target=forzar_cierre, daemon=True).start()
    conectar_cliente(estado)

    if estado["socket"] is None:
        print("[TEST 1] CORRECTO: no conectó (servidor no estaba).")
    else:
        print("[TEST 1] Conectó cuando no debería haber servidor.")
        desconectar_cliente(estado)

    # Test 2: levantar un servidor temporal y conectar
    estado["cerrando"] = False
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PUERTO))
    srv.listen()

    print("\n[TEST 2] Servidor temporal levantado. Conectando cliente...")
    conectar_cliente(estado)

    if estado["socket"] is not None:
        print("[TEST 2] CORRECTO: cliente conectado exitosamente.")
    else:
        print("[TEST 2] No se conectó. Revisá conectar_cliente().")

    desconectar_cliente(estado)
    srv.close()


if __name__ == "__main__":
    ejecutar_test()
