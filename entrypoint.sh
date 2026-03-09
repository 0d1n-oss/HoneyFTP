#!/bin/sh

echo "[*] Inicializando archivos del honeypot..."
python setup_files.py

echo "[*] Iniciando servidor FTP honeypot..."
python main.py
