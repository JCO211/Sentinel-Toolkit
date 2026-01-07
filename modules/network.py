import nmap

def scan_network(ip_range):
    nm = nmap.PortScanner()
    print(f"[*] Escaneando el rango: {ip_range}...")
    nm.scan(hosts=ip_range, arguments='-sn') # -sn es un "ping sweep" rápido
    
    for host in nm.all_hosts():
        print(f"[+] Dispositivo encontrado: {host} | Estado: {nm[host].state()}")

