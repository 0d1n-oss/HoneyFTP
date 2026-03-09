import os
import zipfile
import base64
import random
import string


def random_string(n=12):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=n))


def generate_readme(path):
    file = os.path.join(path, "README.txt")

    content = """
Internal FTP Server
===================

This server hosts backups, documentation and internal tools.

Directories:
- backups/
- configs/
- docs/
- tools/

For issues contact: admin@company.local
"""

    with open(file, "w") as f:
        f.write(content)


def generate_pdf(path):
    file = os.path.join(path, "employee_handbook.pdf")

    # Cabecera PDF simple para parecer real
    pdf_content = """%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Count 1 /Kids [3 0 R] >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R >>
endobj
trailer
<< /Root 1 0 R >>
%%EOF
"""

    with open(file, "w") as f:
        f.write(pdf_content)


def generate_base64_message(path):
    file = os.path.join(path, "encoded_message.txt")

    message = """
Internal credentials archive.
If you are not authorized, delete immediately.
"""

    encoded = base64.b64encode(message.encode()).decode()

    with open(file, "w") as f:
        f.write(encoded)


def generate_script(path):
    file = os.path.join(path, "maintenance_tool.py")

    content = f"""
#!/usr/bin/env python3
# Internal maintenance script

import os
import datetime

LOG_FILE = "maintenance.log"

def run():
    now = datetime.datetime.now()

    with open(LOG_FILE, "a") as f:
        f.write(f"Maintenance run at {{now}}\\n")

    print("System maintenance completed")

if __name__ == "__main__":
    run()
"""

    with open(file, "w") as f:
        f.write(content)


def generate_binary(path):
    file = os.path.join(path, "backup_agent.bin")

    # 50 KB de binario aleatorio
    with open(file, "wb") as f:
        f.write(os.urandom(50 * 1024))


def generate_docs_zip(path):
    file = os.path.join(path, "documentation.zip")

    with zipfile.ZipFile(file, "w") as z:

        z.writestr(
            "network_topology.txt",
            """
Internal Network

Gateway: 192.168.10.1
Database: 192.168.10.15
Backup Server: 192.168.10.22
"""
        )

        z.writestr(
            "credentials_example.txt",
            """
Example Credentials

admin:admin123
backup:backup_pass
ftpuser:ftp123
"""
        )

        z.writestr(
            "api_config.json",
            """
{
  "api_version": "v2",
  "endpoint": "https://api.company.local",
  "timeout": 30
}
"""
        )


def create_files(path):

    os.makedirs(path, exist_ok=True)

    generate_readme(path)
    generate_pdf(path)
    generate_base64_message(path)
    generate_script(path)
    generate_binary(path)
    generate_docs_zip(path)

    print("Archivos públicos generados en:", path)


if __name__ == "__main__":
    create_files("honeypot_public")
