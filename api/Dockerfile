FROM python:3.11-slim

# Instala dependencias del sistema va antes del workdir y es necesario para el manejo de videos
RUN apt-get update && apt-get install -y ffmpeg && apt-get clean

WORKDIR /app

RUN python -m pip install --upgrade pip

#con gpu cuda
#RUN pip install torch torchvision torchaudio 

#Solo con cpu
RUN pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
RUN pip install "fastapi[standard]"
RUN pip install opencv-python
 

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]