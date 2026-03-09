# HoneyFTP

### Un honeypot enfocado a ftp, creando un servidor ftp consigurable. Permite crear un servicio ftp que contiene varios archivos como archivos de logs, archivos comprimidos, configuraciones, etc...
### Los servidores fto son servidores de archivos, la intencion de este programa es crear un servidor ftp como "impostor" para atrapar y visualozar los movimientos de los hackers.

![](images/banner.png)

## Instalacion.

### La instalacion y despliegue puede ser local o desde docker.
### Esto ofrece mas versatilidad, pudiendo desplegar el programa de manera comun, o desde un contenedor en docker.

## Recursos:

-	### python3
-	### python3-pip > pyftpdlib 
-	### docker

### Despliegue.

``` bash
# Clonar repositorio
git clone https://github.com/0d1n-oss/HoneyFTP.git && cd HoneyFTP

# Crear archivos y aplicar configuraciones
python3 setup_files.py

# Iniciar el honeypot
python3 main.py
```

### Docker:

``` bash
# Clonar repositorio
git clone https://github.com/0d1n-oss/HoneyFTP.git && cd HoneyFTP

# Construir imagen
docker build -t honeyftp .

# Iniciar honeypot
docker run -d -p 21:21 honeyftp
```

### El programa guarda logs de las actividades de el servidor ftp, pudiendo tener los datos de el comportamiento de el honeypot.
![](images/info.png)

### Creditos
Copyright © 2025 by [0d1n-oss](https://github.com/0d1n-oss)
