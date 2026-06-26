FROM python:3.12-slim

# Instalar dependencias del sistema necesarias para compilar conectores como pyodbc
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    unixodbc \
    unixodbc-dev \
    && rm -rf /var/lib/apt/lists/*

# Instalar pipenv dentro del contenedor Linux
RUN pip install --no-cache-dir pipenv

# Configurar el directorio de trabajo
WORKDIR /app

# Copiar el archivo de dependencias
COPY Pipfile ./

# MODIFICADO: Quitamos --deploy para que cree el entorno sin exigir un .lock previo
RUN pipenv install --system --skip-lock

# Copiar el resto del código de la API
COPY . .

# Exponer el puerto de FastAPI
EXPOSE 8000

# Comando para arrancar la API en modo desarrollo
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]