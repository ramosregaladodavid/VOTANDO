#!/usr/bin/env python3
import http.server
import socketserver
import os
import socket
import webbrowser
from threading import Thread
import time

# Obtener IP local
def obtener_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

PORT = 8888
DIRECTORIO = r"c:\Users\DavidR\Desktop\PROYECTO JAVA ESTRUCTURA\read2"
IP = obtener_ip()

class MiHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORIO, **kwargs)
    
    def log_message(self, format, *args):
        pass  # Sin logs

print("\n" + "="*60)
print("🌐 SERVIDOR WEB ACTIVADO")
print("="*60)
print(f"\n✓ IP Local: {IP}")
print(f"✓ Puerto: {PORT}")
print(f"\n📱 Abre en tu CELULAR:")
print(f"   http://{IP}:{PORT}/votador_web.html")
print(f"\n💻 O en este PC:")
print(f"   http://localhost:{PORT}/votador_web.html")
print(f"\n📋 Copia esta URL para compartir en WhatsApp:")
print(f"   http://{IP}:{PORT}/votador_web.html")
print(f"\n⏹️  Presiona Ctrl+C para detener\n")

os.chdir(DIRECTORIO)

try:
    with socketserver.TCPServer(("0.0.0.0", PORT), MiHandler) as httpd:
        print("✓ Servidor activo, esperando conexiones...\n")
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\n\n✓ Servidor detenido")
except OSError as e:
    print(f"\n❌ Error: Puerto {PORT} en uso")
    print(f"   Intenta cambiar el puerto en el script")
