import os

#API_BASE_DEFAULT = "http://18.218.234.147:8000/"
API_BASE_DEFAULT = "http://localhost:8000/"

MODEL_DISPLAY = {
    "v8": "⚙ BlitzScan — YOLOv8",
    "v11": "⚡ ÜberVision — YOLOv11"
}



API_HOST = os.getenv("API_HOST", "localhost")
API_PORT = os.getenv("API_PORT", 8000)
API_BASE_URL = f"http://{API_HOST}:{API_PORT}"

