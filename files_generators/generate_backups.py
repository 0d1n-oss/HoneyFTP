import os
import zipfile
import random
import string
from datetime import datetime, timedelta


def random_string(n=12):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=n))


def random_email():
    domains = ["gmail.com", "corp.local", "company.com", "mail.net"]
    return f"{random_string(6).lower()}@{random.choice(domains)}"


def random_date():
    start = datetime.now() - timedelta(days=365)
    end = datetime.now()
    delta = end - start
    return (start + timedelta(days=random.randint(0, delta.days))).strftime("%Y-%m-%d %H:%M:%S")


def generate_sql(path):
    sql_file = os.path.join(path, "db_backup.sql")

    with open(sql_file, "w") as f:
        f.write("-- MySQL dump 10.13\n")
        f.write("-- Host: localhost    Database: production\n")
        f.write(f"-- Dump completed on {datetime.now()}\n\n")

        f.write("""
CREATE TABLE users (
 id INT PRIMARY KEY,
 username VARCHAR(50),
 email VARCHAR(100),
 password_hash VARCHAR(255),
 created_at DATETIME
);

CREATE TABLE api_keys (
 id INT PRIMARY KEY,
 user_id INT,
 api_key VARCHAR(64),
 created_at DATETIME
);

""")

        for i in range(1, 200):
            username = random_string(8)
            email = random_email()
            password = random_string(32)
            created = random_date()

            f.write(
                f"INSERT INTO users VALUES({i}, '{username}', '{email}', '{password}', '{created}');\n"
            )

        for i in range(1, 100):
            key = random_string(40)
            created = random_date()
            user = random.randint(1, 199)

            f.write(
                f"INSERT INTO api_keys VALUES({i}, {user}, '{key}', '{created}');\n"
            )


def generate_env(path):
    env_file = os.path.join(path, ".env")

    content = f"""
APP_ENV=production
APP_DEBUG=false
APP_KEY={random_string(32)}

DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=prod_db
DB_USERNAME=root
DB_PASSWORD={random_string(16)}

REDIS_HOST=127.0.0.1
REDIS_PASSWORD={random_string(12)}

MAIL_HOST=smtp.mailserver.com
MAIL_PORT=587
MAIL_USERNAME=noreply@company.com
MAIL_PASSWORD={random_string(16)}

AWS_ACCESS_KEY_ID={random_string(20)}
AWS_SECRET_ACCESS_KEY={random_string(40)}
"""

    with open(env_file, "w") as f:
        f.write(content)


def generate_logs(path):
    log_file = os.path.join(path, "access.log")

    ips = ["192.168.1.10", "10.0.0.5", "172.16.0.3"]
    endpoints = ["/login", "/api/data", "/admin", "/dashboard"]

    with open(log_file, "w") as f:
        for _ in range(300):
            ip = random.choice(ips)
            date = random_date()
            endpoint = random.choice(endpoints)

            f.write(f'{ip} - - [{date}] "GET {endpoint} HTTP/1.1" 200 532\n')


def generate_zip(path):
    zip_path = os.path.join(path, "config_backup.zip")

    with zipfile.ZipFile(zip_path, "w") as z:

        nginx_conf = """
server {
    listen 80;
    server_name example.com;

    root /var/www/html;

    location / {
        try_files $uri $uri/ =404;
    }
}
"""

        ftp_conf = """
listen=YES
anonymous_enable=NO
local_enable=YES
write_enable=YES
local_umask=022
"""

        z.writestr("nginx/nginx.conf", nginx_conf)
        z.writestr("ftp/vsftpd.conf", ftp_conf)
        z.writestr("app/config.json", '{"debug": false, "version": "1.4.2"}')


def create_files(path):
    os.makedirs(path, exist_ok=True)

    generate_sql(path)
    generate_env(path)
    generate_logs(path)
    generate_zip(path)

    print("Backups honeypot generados en:", path)


if __name__ == "__main__":
    create_files("honeypot_backups")
