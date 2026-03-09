#Imagen base
FROM python:3.12-slim

#Directorio de trabajo
WORKDIR /app

# Copiar todo el proyecto
COPY . .

# Instalar dependencias
RUN pip install --no-cache-dir pyftpdlib

# Crear carpetas necesarias
RUN mkdir -p logs ftp_server

# Otorgar permisos
RUN chmod +x entrypoint.sh

# Exponer puerto FTP
EXPOSE 21

# Ejecutar setup y luego el servidor
ENTRYPOINT ["./entrypoint.sh"]
