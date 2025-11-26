FROM python:3.11-slim-bookworm

# Instala dependencias del sistema va antes del workdir y es necesario para el manejo de videos
RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --upgrade pip setuptools wheel

#con gpu cuda
#RUN pip install torch torchvision torchaudio 

#Solo con cpu
RUN pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
RUN pip install "fastapi[standard]" && \
    pip install opencv-python-headless
 

COPY requirements.txt .
RUN pip install -r requirements.txt --no-cache-dir

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]