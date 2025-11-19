from fastapi import  File, UploadFile, HTTPException,APIRouter
from fastapi.responses import JSONResponse, FileResponse
import torch
from PIL import Image
import io, os
import cv2 
from app.settings import OUTPUT_DIR_IMAGES, class_colors_customimg
from app.detector_drawer import DetectionDrawer 
import numpy as np
from ultralytics import YOLO

router = APIRouter(tags=["PredictImage"], prefix="/predictimage")

modelv8 = YOLO("models/yolov8n.pt")

drawer = DetectionDrawer(font_scale=0.4, thickness=1, class_colors=class_colors_customimg)   

@router.post("/predict_v8/")
async def predict_custom(file: UploadFile = File(...)):
    
    try:
        contents = await file.read()
        image_pil = Image.open(io.BytesIO(contents)).convert("RGB")
        image = np.array(image_pil)

        
        results = modelv8.predict(image, imgsz=640, conf=0.25)

       
        detections = []
        for box in results[0].boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            detections.append({
                "xmin": x1,
                "ymin": y1,
                "xmax": x2,
                "ymax": y2,
                "confidence": conf,
                "class": cls,
                "name": modelv8.names[cls]
            })

        annotated = drawer.draw_detections(image, detections, modelv8.names)
 
        os.makedirs(OUTPUT_DIR_IMAGES, exist_ok=True)
        existing_files = [f for f in os.listdir(OUTPUT_DIR_IMAGES) if f.endswith(".jpg")]
        next_id = len(existing_files) + 1
        filename = f"detec_{next_id}_v8.jpg"
        save_path = os.path.join(OUTPUT_DIR_IMAGES, filename)

        cv2.imwrite(save_path, cv2.cvtColor(annotated, cv2.COLOR_RGB2BGR))

        return JSONResponse({
            "filename": file.filename,
            "detections": detections,
            "saved_image": save_path
        })

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/outputs/{nombre_imagen}")
async def obtener_imagen(nombre_imagen: str):
  
    ruta_imagen = os.path.join(OUTPUT_DIR_IMAGES, nombre_imagen)

    if not os.path.isfile(ruta_imagen):
        raise HTTPException(status_code=404, detail="Imagen no encontrada")

    return FileResponse(ruta_imagen, media_type="image/jpeg")