import nmap
import requests
import socket
import threading
import datetime
from queue import Queue
from scapy.all import ARP, Ether, srp
from cryptography.fernet import Fernet

# Colores Profesionales
RED    = '\033[31m'; GREEN  = '\033[32m'; YELLOW = '\033[33m'
CYAN   = '\033[36m'; RESET  = '\033[0m'

class SentinelTools:

    def _log_finding(self, message):
        """Escribe hallazgos en el reporte central"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open("reporte_sentinel.txt", "a") as f:
                f.write(f"[{timestamp}] {message}\n")
        except: pass

    def _clean_url(self, url):
        return url.replace("http://", "").replace("https://", "").split('/')[0]

    # --- 1. ESCÁNER DE RED ---
    def network_scanner(self, ip_range):
        print(f"\n{CYAN}[*] Iniciando ARP Scan en {ip_range}...{RESET}")
        try:
            res = srp(Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=ip_range), timeout=3, verbose=False)[0]
            print(f"\n{'IP':<16} | {'MAC':<18}")
            for s, r in res: print(f"{r.psrc:<16} | {r.hwsrc:<18}")
        except Exception as e: print(f"{RED}[X] Error: {e}{RESET}")

    # --- 2. NMAP SERVICES ---
    def port_service_scanner(self, target):
        target = self._clean_url(target)
        print(f"\n{CYAN}[*] Escaneando servicios en {target}...{RESET}")
        nm = nmap.PortScanner()
        try:
            nm.scan(target, arguments='-sV -T4 -F')
            for host in nm.all_hosts():
                for proto in nm[host].all_protocols():
                    for port in nm[host][proto].keys():
                        s = nm[host][proto][port]
                        print(f"  [Port {port}] {s['name']} | {s['version']}")
        except Exception as e: print(f"{RED}[X] Error Nmap: {e}{RESET}")

    # --- 3. WEB AUDIT PRO ---
    def web_vuln_scanner_pro(self, url):
        if not url.startswith("http"): url = "http://" + url
        print(f"\n{CYAN}[*] Auditando: {url}{RESET}")
        try:
            res = requests.get(url, timeout=5)
            # Check Headers
            for h in ["Content-Security-Policy", "X-Frame-Options"]:
                if h not in res.headers: print(f"  {RED}[!] Falta: {h}{RESET}")
            # SQLi Check
            r_sqli = requests.get(url + "'", timeout=5)
            if any(e in r_sqli.text.lower() for e in ["sql syntax", "mysql_fetch"]):
                print(f"  {RED}[!!!] SQLi DETECTADO{RESET}")
                self._log_finding(f"SQLi en {url}")
        except: pass

    # --- 4. FUZZER MULTIHILO ---
    def fast_fuzzer(self, url, wordlist):
        if not url.startswith("http"): url = "http://" + url
        queue = Queue()
        try:
            with open(wordlist, 'r') as f:
                for w in f: queue.put(w.strip())
        except: return
        def worker():
            while not queue.empty():
                p = queue.get()
                try:
                    if requests.get(f"{url}/{p}", timeout=2).status_code == 200:
                        print(f"  {GREEN}[200 OK]{RESET} /{p}")
                except: pass
                queue.task_done()
        for _ in range(15): threading.Thread(target=worker, daemon=True).start()
        queue.join()

    # --- 5. OSINT SUBDOMAINS ---
    def subdomain_hunter(self, domain):
        domain = self._clean_url(domain)
        print(f"\n{CYAN}[*] OSINT en {domain}...{RESET}")
        for s in ["admin", "dev", "vpn", "mail", "api"]:
            try:
                ip = socket.gethostbyname(f"{s}.{domain}")
                print(f"  {GREEN}[+]{RESET} {s}.{domain} -> {ip}")
            except: pass

    # --- 6. CIFRADO AES ---
    def encrypt_file(self, filename):
        try:
            key = Fernet.generate_key()
            f = Fernet(key)
            with open(filename, "rb") as file: data = file.read()
            with open(filename, "wb") as file: file.write(f.encrypt(data))
            with open("key.txt", "wb") as k: k.write(key)
            print(f"{GREEN}[+] Cifrado con éxito. Llave: key.txt{RESET}")
        except: print(f"{RED}[X] Error al cifrar.{RESET}")

    # --- 7. DESCIFRADO AES ---
    def decrypt_file(self, filename):
        try:
            with open("key.txt", "rb") as k: key = k.read()
            f = Fernet(key)
            with open(filename, "rb") as file: enc_data = file.read()
            with open(filename, "wb") as file: file.write(f.decrypt(enc_data))
            print(f"{GREEN}[+] Archivo recuperado.{RESET}")
        except: print(f"{RED}[X] Error: Falta key.txt o archivo corrupto.{RESET}")

    # --- 8. GENERADOR DE WORDLISTS ---
    def generate_wordlist(self, name):
        print(f"\n{CYAN}[*] Generando diccionario para: {name}{RESET}")
        years = ["2023", "2024", "2025", "2026"]
        chars = ["!", "123", "@", "_"]
        wordlist_name = f"wordlist_{name}.txt"
        try:
            with open(wordlist_name, "w") as f:
                for y in years:
                    for c in chars:
                        f.write(f"{name}{y}{c}\n")
                        f.write(f"{name.capitalize()}{c}{y}\n")
            print(f"{GREEN}[+] Diccionario '{wordlist_name}' creado con éxito.{RESET}")
        except Exception as e: print(f"{RED}[X] Error: {e}{RESET}")
