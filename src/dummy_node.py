#!/usr/bin/env python3
import socket
import sys
import time

def run_dummy_node(port: int):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind(('127.0.0.1', port))
        server.listen(1024)
        print(f"[+] Dummy RPC Node operativo. Escuchando en 127.0.0.1:{port}")
        
        while True:
            # Aceptamos conexiones pasivamente para simular un socket de red abierto
            client, addr = server.accept()
            # No cerramos el cliente inmediatamente para generar bloat de sockets
            
    except KeyboardInterrupt:
        print("\n[*] Apagando Dummy Node. Liberando puerto.")
    except Exception as e:
        print(f"[!] Fallo crítico en el nodo: {e}")
    finally:
        server.close()
        sys.exit(0)

if __name__ == "__main__":
    target_port = 9933
    run_dummy_node(target_port)
