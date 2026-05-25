#!/usr/bin/env python3
import socket
import sys
import time

def local_dos_check(port: int, connections: int):
    print(f"[*] Iniciando P2P RAFT Auditor en 127.0.0.1:{port} - Target: {connections} sockets concurrentes")
    sockets = []
    success_count = 0
    
    try:
        for i in range(connections):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.0)
            s.connect(('127.0.0.1', port))
            sockets.append(s)
            success_count += 1
            
            if success_count % 100 == 0:
                print(f"[>] {success_count} conexiones abiertas y retenidas...")
                
        print(f"[!] Vulnerabilidad de Asimetría Detectada. Se abrieron {success_count} conexiones sin mitigación.")
        print("[!] OPSEC comprometida: El kernel permitió agotar los descriptores sin rate-limiting.")
        
    except ConnectionRefusedError:
        print(f"\n[+] Mitigación Activa detectada (Connection Refused) en la conexión {success_count}.")
    except socket.timeout:
        print(f"\n[+] Mitigación Activa detectada (Drop/Timeout) en la conexión {success_count}.")
    except Exception as e:
        print(f"\n[+] Interrupción del sistema detectada en conexión {success_count}: {e}")
    finally:
        print("[*] Limpiando memoria y liberando sockets...")
        for s in sockets:
            s.close()
        print("[*] Auditoría finalizada.")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python p2p_raft_auditor.py <puerto> <conexiones>")
        sys.exit(1)
        
    target_port = int(sys.argv[1])
    max_conn = int(sys.argv[2])
    local_dos_check(target_port, max_conn)
