# Dockerfile.front

# Imagen base de Python
FROM python:3.11-slim

# Directorio de trabajo
WORKDIR /app

RUN python -m pip install --upgrade pip

# Instalamos dependencias
RUN pip install --no-cache-dir streamlit requests pillow

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Exponemos el puerto por defecto de Streamlit
EXPOSE 8501

# Comando para iniciar la app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

