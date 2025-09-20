# Usamos Python 3.10 slim
FROM python:3.10-slim

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiamos requirements.txt y los instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos todo el proyecto
COPY . .

# Comando por defecto para ejecutar la app
CMD ["python", "app.py"]
