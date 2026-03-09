from datetime import datetime
import os

LOG_FILE = "ftp_server/logs/activity.log"

def log_login_attempt(username, password, ip):
    entry = f"{datetime.now()} | LOGIN | IP: {ip} | User: {username} | Pass: {password}\n"
    with open(LOG_FILE, "a") as f:
        f.write(entry)
    print(entry.strip())

def log_file_download(ip, filename):
    entry = f"{datetime.now()} | DOWNLOAD | IP: {ip} | File: {filename}\n"
    with open(LOG_FILE, "a") as f:
        f.write(entry)
    print(entry.strip())

def log_file_upload(ip, filename):
    entry = f"{datetime.now()} | UPLOAD | IP: {ip} | File: {filename}\n"
    with open(LOG_FILE, "a") as f:
        f.write(entry)
    print(entry.strip())
