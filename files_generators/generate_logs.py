import os
from datetime import datetime
import random

def create_files(path):
    """Genera logs iniciales simulando actividad previa."""

    access_log = os.path.join(path, "access.log")
    error_log = os.path.join(path, "error.log")
    ftp_log = os.path.join(path, "ftp.log")

    # Logs de acceso
    ips = ["192.168.1.5", "10.0.0.12", "172.16.0.7"]
    users = ["ftpuser", "admin", "guest"]
    access_entries = []
    for _ in range(5):
        ts = datetime.now().strftime("%b %d %H:%M:%S")
        entry = f"{ts} Connection from {random.choice(ips)} user:{random.choice(users)}"
        access_entries.append(entry)
    with open(access_log, "w") as f:
        f.write("\n".join(access_entries))

    # Logs de errores
    error_entries = [
        f"{datetime.now().strftime('%b %d %H:%M:%S')} Failed login attempt for user 'evilbot'",
        f"{datetime.now().strftime('%b %d %H:%M:%S')} File not found: secret.txt"
    ]
    with open(error_log, "w") as f:
        f.write("\n".join(error_entries))

    # Log general de FTP
    ftp_entries = [
        f"{datetime.now().strftime('%b %d %H:%M:%S')} FTP server started",
        f"{datetime.now().strftime('%b %d %H:%M:%S')} Max clients set to 50"
    ]
    with open(ftp_log, "w") as f:
        f.write("\n".join(ftp_entries))
