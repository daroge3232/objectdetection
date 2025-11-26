import os

API_BASE_EC2 = "http://3.138.111.138:8000"
API_BASE_DOCKER = "http://localhost:8000"

MODEL_DISPLAY = {
    "v8": "⚙ BlitzScan — YOLOv8",
    "v11": "⚡ ÜberVision — YOLOv11"
}
#http://3.138.111.138/


API_HOST = os.getenv("API_HOST", "3.138.111.138")
API_PORT = os.getenv("API_PORT", 8000)
API_BASE_URL = f"http://{API_HOST}:{API_PORT}"

