⚠️ Descargo de Responsabilidad (Disclaimer)

Este software ha sido creado exclusivamente con fines educativos y para auditorías autorizadas. El uso de esta herramienta contra objetivos sin consentimiento previ
o es ilegal. El desarrollador no se hace responsable del mal uso de este programa. 🛡️ Sentinel-Toolkit Pro v2.0

📖 Guía de Uso: Sentinel-PRO v3.0

Requisito previo: Ejecutar siempre con permisos de superusuario para permitir el escaneo de red crudo (Raw Sockets). sudo python3 main.py
🛠️ Descripción de los Módulos
Opción	Módulo	Cómo usarlo	Objetivo
1	Red (ARP)	Introduce el rango (ej. 192.168.1.0/24)	Descubrir dispositivos conectados y sus direcciones MAC en tu LAN.
2	Servicios	Pon una IP o dominio (ej. scanme.nmap.org)	Identificar puertos abiertos y las versiones exactas del software (SSH, Apache, etc).
3	Escaneo Web	Introduce una URL (ej. http://sitio.com/id=1)	Detectar fallos de Inyección SQL, XSS y ejecución de comandos (RCE).
4	Fuzzer	URL Base + Diccionario (diccionario.txt)	Encontrar carpetas ocultas como /admin, /config o /backup.
5	OSINT	Introduce un dominio (ej. google.com)	Enumerar subdominios activos vinculados a la organización.
6	Cifrar	Nombre del archivo (ej. datos.txt)	Protege archivos con AES-256. Genera una llave key.txt necesaria para el rescate.
7	Descifrar	Nombre del archivo cifrado	Restaura el archivo a su estado original usando la llave generada.
8	Wordlist	Nombre de la víctima o empresa	Crea un diccionario personalizado combinando nombres y años para ataques dirigidos.

# Sentinel-PRO v3.0
**Advanced Security Audit & Penetration Testing Toolkit**

Sentinel-PRO es una suite de herramientas desarrollada en Python para auditorías de seguridad ética.

### Características:
* **Reconocimiento:** ARP Scanning y Nmap Service Discovery.
* **Web Audit:** Detección de SQLi, XSS y RCE.
* **Intrusión:** Fuzzer multihilo y OSINT de subdominios.
* **Criptografía:** Cifrado de archivos con AES-256.

### Instalación(Iniciar en entorno virtual):
1. `git clone https://github.com/TU_USUARIO/Sentinel-Toolkit.git`
2. `cd Sentinel-Toolkit`
3. `pip install -r requirements.txt`
4. `sudo python3 main.py`
