from fastapi import File, UploadFile, HTTPException, APIRouter
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
import torch
from PIL import Image
import io, os
import cv2
from app.settings import OUTPUT_DIR_VIDEO

from app.detector_drawer import DetectionDrawer
from ultralytics import YOLO
import subprocess, shutil
from pathlib import Path

router = APIRouter(tags=["PredictVideo3"], prefix="/predictVideo3")

modelv8 = YOLO("models/yolov11.pt")

drawer = DetectionDrawer(font_scale=0.4, thickness=1)


@router.post("/predict_videov8cust/")
async def predict_video(file: UploadFile = File(...)):
    try:

        if not file.filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
            raise HTTPException(status_code=400, detail="Formato de video no permitido")

        upload_dir = Path("uploads")
        upload_dir.mkdir(exist_ok=True)
        video_path = upload_dir / file.filename

        with open(video_path, "wb") as f:
            f.write(await file.read())

        temp_dir = Path("outputs/temp_videos")
        output_dir = Path("outputs/detectionsvideo")
        temp_dir.mkdir(parents=True, exist_ok=True)
        output_dir.mkdir(parents=True, exist_ok=True)

        base_name = Path(file.filename).stem
        counter = 1
        while (output_dir / f"{base_name}_v8_{counter}.mp4").exists():
            counter += 1
        final_output_path = output_dir / f"{base_name}_v8_{counter}.mp4"

        url_video = str("/videos/" + final_output_path.name)

        # --------------------------------------------------------
        # 🔥 FIX: Guardar directamente en H.264 (evita recodificar)
        # --------------------------------------------------------
        temp_video_path = temp_dir / f"{base_name}_temp.mp4"

        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            raise HTTPException(status_code=400, detail="No se pudo abrir el video")

        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        # H.264 directo → elimina carga pesada de CPU →
        # evita FFmpeg recodificando
        fourcc = cv2.VideoWriter_fourcc(*'avc1')
        out = cv2.VideoWriter(str(temp_video_path), fourcc, fps, (width, height))

        # ==========================================================
        # 🔥 FIX: persistencia de detecciones para evitar parpadeo
        # ==========================================================
        frame_count = 0
        last_annotated = None

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame_count += 1

            if frame_count % 3 == 0:
                results = modelv8.predict(frame, verbose=False, imgsz=480, device="cpu")
                detections = []

                for r in results:
                    for b in r.boxes:
                        detections.append({
                            "xmin": float(b.xyxy[0][0]),
                            "ymin": float(b.xyxy[0][1]),
                            "xmax": float(b.xyxy[0][2]),
                            "ymax": float(b.xyxy[0][3]),
                            "confidence": float(b.conf[0]),
                            "class": int(b.cls[0]),
                        })

                annotated_frame = drawer.draw_detections(frame, detections, modelv8.names)
                last_annotated = annotated_frame.copy()

            else:
                annotated_frame = last_annotated if last_annotated is not None else frame

            out.write(annotated_frame)

        cap.release()
        out.release()

        # ----------------------------------------------------------
        # 🔥 FIX FINAL — SIN RECODIFICAR → solo copiar el resultado
        # ----------------------------------------------------------
        shutil.copy(str(temp_video_path), str(final_output_path))

        shutil.rmtree(temp_dir, ignore_errors=True)

        return JSONResponse(
            content={
                "message": "Video procesado correctamente con cajas personalizadas",
                "input_file": str(video_path),
                "output_video_url": url_video
            },
            status_code=200
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar el video: {str(e)}")


@router.get("/get_video1/{filename}")
async def get_video(filename: str):

    try:
        output_dir = "outputs/detectionsvideo"
        video_path = os.path.join(output_dir, filename)

        if not os.path.exists(video_path):
            raise HTTPException(status_code=404, detail="El video no existe")

        return FileResponse(
            path=video_path,
            media_type="video/mp4",
            filename=filename
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el video: {str(e)}")


@router.get("/ver_video", response_class=HTMLResponse)
async def ver_video(filename: str):
    output_dir = "/videos"
    video_path = os.path.join(output_dir, filename)

    return JSONResponse(
        content={"URL_video": str(video_path)},
        status_code=200
    )
