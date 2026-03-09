import os
import logging
import time
from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer
from handlers import log_login_attempt, log_file_download, log_file_upload

FTP_ROOT = "ftp_server"
LOG_DIR = "logs"

# Crear carpeta logs si no existe
os.makedirs(LOG_DIR, exist_ok=True)

# Configurar logging
logging.basicConfig(
    filename=os.path.join(LOG_DIR, "honeypot.log"),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# Autorizar usuarios
authorizer = DummyAuthorizer()
authorizer.add_user("ftpuser", "password123", FTP_ROOT, perm="elradfmw")
authorizer.add_anonymous(FTP_ROOT)

# Handler personalizado
class CustomHandler(FTPHandler):

    def on_connect(self):
        logging.info(f"Connection from {self.remote_ip}:{self.remote_port}")

    def on_disconnect(self):
        logging.info(f"Disconnected {self.remote_ip}")

    def on_login(self, username):
        logging.info(f"Login success | user={username} | ip={self.remote_ip}")
        log_login_attempt(username, "<unknown>", self.remote_ip)

    def on_login_failed(self, username, password):
        logging.warning(f"Login failed | user={username} | pass={password} | ip={self.remote_ip}")

    def on_file_sent(self, file):
        logging.info(f"Download | ip={self.remote_ip} | file={file}")
        log_file_download(self.remote_ip, file)

    def on_file_received(self, file):
        logging.info(f"Upload | ip={self.remote_ip} | file={file}")
        log_file_upload(self.remote_ip, file)

# Banner ASCII
console_banner = r"""
 /$$   /$$                                         /$$$$$$$$ /$$$$$$$$ /$$$$$$$
| $$  | $$                                        | $$_____/|__  $$__/| $$__  $$
| $$  | $$  /$$$$$$  /$$$$$$$   /$$$$$$  /$$   /$$| $$         | $$   | $$  \ $$
| $$$$$$$$ /$$__  $$| $$__  $$ /$$__  $$| $$  | $$| $$$$$      | $$   | $$$$$$$/
| $$__  $$| $$  \ $$| $$  \ $$| $$$$$$$$| $$  | $$| $$__/      | $$   | $$____/
| $$  | $$| $$  | $$| $$  | $$| $$_____/| $$  | $$| $$         | $$   | $$
| $$  | $$|  $$$$$$/| $$  | $$|  $$$$$$$|  $$$$$$$| $$         | $$   | $$
|__/  |__/ \______/ |__/  |__/ \_______/ \____  $$|__/         |__/   |__/
                                          /$$  | $$
                                         |  $$$$$$/
                                          \______/
"""

ftp_banner = r"""
220 Welcome to FakeFTP 1.0
220 Authorized access only
"""

# Limpiar pantalla (seguro en Docker)
os.system("tput reset 2>/dev/null || true")
time.sleep(1)

# Mostrar banner en consola
print(console_banner)
print("[*] Honeypot FTP corriendo...")

logging.info("FTP Honeypot started")

# Crear handler y asignar banner para clientes FTP
handler = CustomHandler
handler.authorizer = authorizer
handler.banner = ftp_banner

# Crear servidor
server = FTPServer(("0.0.0.0", 21), handler)
server.serve_forever()
