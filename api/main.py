from app import images as images_router
from app import video as video_router
from app import video2 as video2_router
from app import video3 as video3_router
from fastapi import FastAPI

from fastapi.staticfiles import StaticFiles

app = FastAPI(title="YOLOv8n Detection API")

app.mount("/videos", StaticFiles(directory="outputs/detectionsvideo"), name="videos")

app.include_router(images_router.router)
app.include_router(video3_router.router)
app.include_router(video2_router.router)
