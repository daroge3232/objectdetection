from pathlib import Path

OUTPUT_DIR_IMAGES = Path("outputs/detections")

OUTPUT_DIR_VIDEO = Path("outputs/detectionsvideo")

class_colors_customimg= {
            "object": {
                "box_color": (114, 247, 119),     
                "text_color": (114, 247, 119)  
            },
            "empty": {
                "box_color": (254, 0, 50),    
                "text_color": (254, 0, 50)        
            }
        }