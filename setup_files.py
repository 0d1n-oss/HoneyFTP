import os
from files_generators import generate_pub_files, generate_backups, generate_config, generate_logs

FTP_ROOT = "ftp_server"

# Crear carpetas base
folders = ["pub", "logs", "backups", "incoming", "config"]
for folder in folders:
    os.makedirs(os.path.join(FTP_ROOT, folder), exist_ok=True)

# Generar archivos
generate_pub_files.create_files(os.path.join(FTP_ROOT, "pub"))
generate_backups.create_files(os.path.join(FTP_ROOT, "backups"))
generate_config.create_files(os.path.join(FTP_ROOT, "config"))
generate_logs.create_files(os.path.join(FTP_ROOT, "logs"))

print("[*] Archivos y estructura de FTP creados correctamente.")
