# ============================================================
#  CHALLENGE 8 — Emisor con nombre de usuario y cierre limpio
#  Nivel: Hard | Categoría: Mensajes
# ============================================================
#
#  OBJETIVO:
#  Implementar enviar_mensajes() para que lea input del usuario,
#  lo envíe al servidor con el nombre antepuesto, y maneje el
#  cierre limpio de todos los hilos con Ctrl+C.
#
#  FUNCIONES A COMPLETAR:
#    → enviar_mensajes()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → conectar_cliente()
#    → desconectar_cliente()
#    → recibir_mensajes()
#    → iniciar_cliente()   ← orquesta todo, léela para entender el contexto
# ============================================================

import socket
import threading
import time

HOST   = "127.0.0.1"
PUERTO = 6869
BUFFER = 1024
DELAY  = 3


def enviar_mensajes(estado, nombre, hilo_receptor):
    """
    Bucle principal del cliente. Lee input del usuario y lo envía.
    Maneja Ctrl+C para cerrar todos los recursos limpiamente.

    Parámetros:
        estado        : dict con 'socket' y 'cerrando'
        nombre        : string con el nombre de usuario
        hilo_receptor : Thread del receptor (para hacer join al cerrar)

    # PSEUDOCODIGO:
    #
    # Repetir SIEMPRE (bucle infinito):
    #
    #   1. Intentar leer input con try/except:
    #
    #      1.1. texto = input()
    #               → input() es BLOQUEANTE: espera al usuario
    #               → mientras espera, el hilo receptor sigue corriendo
    #
    #      1.2. SI estado['socket'] es None:
    #               → imprimir "[SISTEMA] Sin conexión activa"
    #               → continuar (no intentar enviar)
    #
    #      1.3. Construir el mensaje completo:
    #               mensaje = f"{nombre}: {texto}".encode("utf-8")
    #                   → encode() convierte str → bytes (los sockets usan bytes)
    #
    #      1.4. Enviar con sendall():
    #               estado['socket'].sendall(mensaje)
    #                   → sendall garantiza que TODOS los bytes se envíen
    #                   → a diferencia de send() que puede enviar parcial
    #
    #   2. SI lanza OSError:
    #          SI NO estado['cerrando']:
    #              → imprimir "[SISTEMA] Error al enviar el mensaje"
    #          → llamar a desconectar_cliente(estado)
    #
    #   3. SI lanza KeyboardInterrupt (Ctrl+C):
    #          → imprimir "[SISTEMA] Cerrando cliente..."
    #          → marcar estado['cerrando'] = True
    #            (esto le avisa al hilo receptor que debe terminar)
    #          → llamar a desconectar_cliente(estado)
    #            (cierra el socket → recv() en el receptor lanza OSError → termina)
    #          → hilo_receptor.join(timeout=1)
    #            (esperar hasta 1 segundo a que el receptor termine)
    #          → break (salir del bucle)
    """
    while True:
        try:
            text = input()
            if estado['socket'] is None:
                print('sin conexion activa')
                continue
            mensaje = text.encode('utf-8')
            estado['socket'].sendall(mensaje)
        except OSError:
            if not estado['cerrando']:
                print('error al enviar el mensaje')
            desconectar_cliente(estado)
        except KeyboardInterrupt:
            print('cerrando cliente')
            estado['cerrando'] = True
            desconectar_cliente(estado)
            hilo_receptor.join(timeout = 1)
            break

# ── Ya implementado ──────────────────────────────────────────
def conectar_cliente(estado):
    while estado["socket"] is None and not estado["cerrando"]:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((HOST, PUERTO))
            estado["socket"] = sock
            print(f"[SISTEMA] Conectado al servidor {HOST}:{PUERTO}")
            return
        except ConnectionRefusedError:
            print(f"[SISTEMA] Reintentando en {DELAY}s...")
            time.sleep(DELAY)
        except OSError:
            if not estado["cerrando"]:
                time.sleep(DELAY)


def desconectar_cliente(estado):
    if estado["socket"] is not None:
        try:
            estado["socket"].close()
        except OSError:
            pass
        estado["socket"] = None


def recibir_mensajes(estado):
    while True:
        if estado["cerrando"]:
            break
        if estado["socket"] is None:
            conectar_cliente(estado)
            continue
        try:
            mensaje = estado["socket"].recv(BUFFER)
            if not mensaje:
                raise ConnectionError
            print(f"\n{mensaje.decode('utf-8')}")
        except (ConnectionError, OSError):
            if estado["cerrando"]:
                break
            print("[SISTEMA] Conexión perdida")
            desconectar_cliente(estado)
            time.sleep(DELAY)


def iniciar_cliente():
    """
    Orquesta el inicio del cliente:
    1. Pide el nombre de usuario
    2. Crea el estado compartido
    3. Conecta al servidor
    4. Lanza el hilo receptor (daemon)
    5. Llama a enviar_mensajes() en el hilo principal
    """
    nombre = input("Username: ")
    estado = {"socket": None, "cerrando": False}

    conectar_cliente(estado)

    hilo_receptor = threading.Thread(
        target=recibir_mensajes,
        args=(estado,),
        daemon=True,
    )
    hilo_receptor.start()

    # Tu función va aquí ↓
    enviar_mensajes(estado, nombre, hilo_receptor)


if __name__ == "__main__":
    iniciar_cliente()
