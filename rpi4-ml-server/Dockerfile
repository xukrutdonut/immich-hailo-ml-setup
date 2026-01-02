# Usar la misma versión de Debian que el host (Trixie/testing)
FROM debian:trixie-slim

# Instalar Python 3.13 y dependencias
RUN apt-get update && apt-get install -y     python3 python3-pip python3-dev     curl wget     build-essential gcc g++ cmake     libglib2.0-0 libsm6 libxext6 libxrender-dev libgomp1     libjpeg-dev zlib1g-dev libpng-dev libtiff-dev libwebp-dev     libopenblas-dev liblapack-dev gfortran     && rm -rf /var/lib/apt/lists/*

# Crear enlace simbólico para python
RUN ln -s /usr/bin/python3 /usr/bin/python

WORKDIR /app

# Instalar paquetes Python
RUN pip3 install --break-system-packages     flask     gunicorn     pillow     requests     psycopg2-binary     numpy     opencv-python-headless

# Copiar librerías de Hailo
COPY hailo_libs/hailo_platform /usr/local/lib/python3.13/dist-packages/hailo_platform
COPY hailo_libs/libhailort.so* /usr/lib/

# Copiar código
COPY app.py app.py
COPY config.py .

# Crear directorios
RUN mkdir -p /app/logs /app/models

EXPOSE 3003

ENV PYTHONUNBUFFERED=1     FLASK_ENV=production     LD_LIBRARY_PATH=/usr/lib     PYTHONPATH=/usr/local/lib/python3.13/dist-packages

CMD ["python", "app.py"]
