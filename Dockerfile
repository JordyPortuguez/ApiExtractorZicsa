FROM python:3.12-slim

# Instalar dependencias del sistema necesarias para compilar conectores como pyodbc
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    gnupg2 \
    unixodbc \
    unixodbc-dev \
    && mkdir -p /usr/share/keyrings \
    && curl -fsSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor -o /usr/share/keyrings/microsoft-prod.gpg \
    && echo "deb [arch=amd64,arm64,armhf signed-by=/usr/share/keyrings/microsoft-prod.gpg] https://packages.microsoft.com/debian/12/prod bookworm main" > /etc/apt/sources.list.d/mssql-release.list \
    && apt-get update \
    && ACCEPT_EULA=Y apt-get install -y msodbcsql18 \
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