# ============================================================
#  CHALLENGE 7 — Hilo receptor con reconexión automática
#  Nivel: Medium | Categoría: Cliente
# ============================================================
#
#  OBJETIVO:
#  Implementar recibir_mensajes() para que escuche mensajes
#  del servidor en un hilo secundario y se reconecte si la
#  conexión se pierde.
#
#  FUNCIONES A COMPLETAR:
#    → recibir_mensajes()   ← ESTA ES LA TUYA
#
#  FUNCIONES YA IMPLEMENTADAS (no tocar):
#    → conectar_cliente()
#    → desconectar_cliente()
#    → ejecutar_test()
# ============================================================

import socket
import threading
import time

HOST   = "127.0.0.1"
PUERTO = 6869
BUFFER = 1024
DELAY  = 2


def recibir_mensajes(estado):
    """
    Corre en un hilo secundario. Recibe mensajes del servidor
    en un bucle. Si se pierde la conexión, intenta reconectarse.

    Parámetros:
        estado : dict con claves:
                   'socket'   → socket activo o None
                   'cerrando' → True cuando el usuario quiere salir

    # PSEUDOCODIGO:
    #
    # Repetir SIEMPRE (bucle infinito):
    #
    #   1. SI estado['cerrando'] es True:
    #          → salir del bucle (break)
    #
    #   2. SI estado['socket'] es None:
    #          → llamar a conectar_cliente(estado)
    #            para reconectarse
    #          → continuar al inicio del bucle (continue)
    #
    #   3. Intentar recibir con try/except (ConnectionError, OSError):
    #
    #      3.1. mensaje = estado['socket'].recv(BUFFER)
    #               → recv() bloquea hasta que llegan datos
    #
    #      3.2. SI mensaje está vacío (b''):
    #               → el servidor cerró la conexión
    #               → lanzar ConnectionError para ir al except
    #
    #      3.3. SI mensaje tiene contenido:
    #               → decodificar en UTF-8
    #               → imprimir el mensaje
    #
    #   4. En el except (ConnectionError o OSError):
    #          SI estado['cerrando'] → break (salida limpia)
    #          SINO:
    #              → imprimir "[SISTEMA] Conexión perdida"
    #              → llamar a desconectar_cliente(estado)
    #              → esperar DELAY segundos antes de reconectar
    """
    while True:
        if estado['cerrando'] == True:
            break
        if estado['socket'] == None:
            conectar_cliente(estado)
            continue
        try:
            mensaje = estado['socket'].recv(BUFFER)
            if not mensaje:
                raise ConnectionError
            print(f'\n{mensaje.decode('utf-8')}')
        except (ConnectionError,OSError):
            if estado['cerrando']:
                break
            else:
                print('conexion perdida')
                desconectar_cliente(estado)
                time.sleep(DELAY)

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


def ejecutar_test():
    mensajes_recibidos = []

    # Servidor temporal que envía mensajes
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PUERTO))
    srv.listen()

    def servidor_simulado():
        try:
            srv.settimeout(3)
            cli, _ = srv.accept()
            time.sleep(0.3)
            cli.send("Mensaje 1 del servidor".encode())
            time.sleep(0.3)
            cli.send("Mensaje 2 del servidor".encode())
            time.sleep(0.5)
            cli.close()   # Simula caída del servidor
        except Exception:
            pass
        finally:
            srv.close()

    threading.Thread(target=servidor_simulado, daemon=True).start()

    estado = {"socket": None, "cerrando": False}

    # Patchear print para capturar mensajes recibidos
    import builtins
    orig_print = builtins.print
    def mock_print(*args, **kwargs):
        texto = " ".join(str(a) for a in args)
        if "Mensaje" in texto and "servidor" in texto:
            mensajes_recibidos.append(texto)
        orig_print(*args, **kwargs)
    builtins.print = mock_print

    hilo = threading.Thread(target=recibir_mensajes, args=(estado,), daemon=True)
    hilo.start()

    time.sleep(2.5)
    estado["cerrando"] = True
    desconectar_cliente(estado)
    hilo.join(timeout=2)

    builtins.print = orig_print

    if len(mensajes_recibidos) >= 2:
        print(f"[TEST] CORRECTO: se recibieron {len(mensajes_recibidos)} mensajes.")
    else:
        print(f"[TEST] Solo se recibieron {len(mensajes_recibidos)} mensajes. Revisá recibir_mensajes().")


if __name__ == "__main__":
    ejecutar_test()
