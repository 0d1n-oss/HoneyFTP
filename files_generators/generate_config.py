import os

def create_files(path):
    """Genera archivos de configuración de servidor simulados."""
    ftp_conf = os.path.join(path, "ftp.conf")
    with open(ftp_conf, "w") as f:
        f.write("# FTP server configuration placeholder\npassive_ports=30000-30010\nmax_clients=50\nmax_per_ip=5")

    users_conf = os.path.join(path, "users.conf")
    with open(users_conf, "w") as f:
        f.write("ftpuser,password123\nanonymous,")
