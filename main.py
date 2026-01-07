import os
import sys
import time
from modules.tools import SentinelTools

# Colores de interfaz
C = '\033[36m'  # Cyan
G = '\033[32m'  # Verde
R = '\033[31m'  # Rojo
Y = '\033[33m'  # Amarillo
B = '\033[34m'  # Azul
W = '\033[0m'   # Blanco

def banner():
    os.system('clear')
    print(f"{C}")
    print(r"""
    ███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗     
    ██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║     
    ███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║     
    ╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║     
    ███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗
    ╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝
    """)
    print(f"        -- SENTINEL PRO: COMPLETE AUDIT SUITE (V3.0) -- {W}\n")

def main():
    st = SentinelTools()
    while True:
        banner()
        print(f" {B}--- RECONOCIMIENTO Y ESCANEO ---{W}")
        print(f"  {G}[1]{W} Escaneo de Red Local (ARP)")
        print(f"  {G}[2]{W} Auditoría de Puertos y Versiones (Nmap)")
        print(f"  {G}[3]{W} Escaneo Web PRO (SQLi, XSS, RCE)")
        
        print(f"\n {B}--- INTRUSIÓN Y DESCUBRIMIENTO ---{W}")
        print(f"  {G}[4]{W} Fuzzer Multihilo (Rutas Ocultas)")
        print(f"  {G}[5]{W} OSINT: Enumeración de Subdominios")
        print(f"  {G}[8]{W} Generador de Diccionarios (Custom Wordlist)")
        
        print(f"\n {B}--- SEGURIDAD Y CRIPTOGRAFÍA ---{W}")
        print(f"  {G}[6]{W} Cifrado de Archivos (AES-256)")
        print(f"  {G}[7]{W} Descifrado de Archivos (AES-256)")
        
        print(f"\n  {R}[0]{W} Salir del Sistema")
        
        try:
            choice = input(f"\n{C}Sentinel-PRO > {W}")

            if choice == "1":
                rango = input(f"\n{Y}Rango de red (ej. 192.168.1.0/24): {W}")
                st.network_scanner(rango)
            
            elif choice == "2":
                target = input(f"\n{Y}Objetivo (IP o Dominio): {W}")
                st.port_service_scanner(target)
                
            elif choice == "3":
                url = input(f"\n{Y}URL con parámetro (ej. http://site.com/id=): {W}")
                st.web_vuln_scanner_pro(url)
                
            elif choice == "4":
                u = input(f"\n{Y}URL Base: {W}")
                d = input(f"{Y}Diccionario (nombre del archivo): {W}")
                st.fast_fuzzer(u, d)
                
            elif choice == "5":
                dom = input(f"\n{Y}Dominio a investigar: {W}")
                st.subdomain_hunter(dom)

            elif choice == "6":
                archivo = input(f"\n{Y}Archivo a CIFRAR: {W}")
                st.encrypt_file(archivo)

            elif choice == "7":
                archivo = input(f"\n{Y}Archivo a DESCIFRAR: {W}")
                st.decrypt_file(archivo)

            elif choice == "8":
                nombre = input(f"\n{Y}Nombre de la víctima/empresa: {W}")
                st.generate_wordlist(nombre)

            elif choice == "0":
                print(f"\n{R}[!] Apagando Sentinel-PRO...{W}")
                break
            
            else:
                print(f"{R}[X] Opción no válida.{W}")

            input(f"\n{Y}Presiona Enter para continuar...{W}")

        except KeyboardInterrupt:
            print(f"\n{R}[!] Operación cancelada.{W}")
            break
        except Exception as e:
            print(f"{R}[X] Error: {e}{W}")
            time.sleep(2)

if __name__ == "__main__":
    if os.geteuid() != 0:
        sys.exit(f"{R}[!] ERROR: Sentinel-PRO requiere privilegios SUDO.{W}")
    main()
