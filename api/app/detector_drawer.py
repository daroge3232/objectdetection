import cv2
import numpy as np

class DetectionDrawer:

    class_colors_custom= {
            "object": {
                "box_color": (114, 247, 119),     
                "text_color": (114, 247, 119)  
            },
            "empty": {
                "box_color": (50, 0, 254),    
                "text_color": (50, 0, 254)        
            }
        }
    
    def __init__(self, font_scale=0.5, thickness=1, class_colors=class_colors_custom):
       
        self.font_scale = font_scale
        self.thickness = thickness

     
        self.class_colors = class_colors

        # Colores por defecto (si alguna clase no está definida)
        self.default_box_color = (0, 255, 0)   
        self.default_text_color = (255, 255, 255)  

    def draw_detections(self, image, detections, names):
       
        if not isinstance(image, np.ndarray):
            image = np.array(image)

        
        counts = {"object": 0, "empty": 0}


        for det in detections:
            x1, y1, x2, y2 = int(det["xmin"]), int(det["ymin"]), int(det["xmax"]), int(det["ymax"])
            conf = det["confidence"]
            cls = int(det["class"])
            label_name = names[cls]
            label = f"{label_name} {conf:.2f}"

        
            if label_name in counts:
                counts[label_name] += 1

          
            colors = self.class_colors.get(label_name, {})
            box_color = colors.get("box_color", self.default_box_color)
            text_color = colors.get("text_color", self.default_text_color)

       
            cv2.rectangle(image, (x1, y1), (x2, y2), box_color, 10)#grosor de la caja

        
            (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, self.font_scale, self.thickness)
            cv2.rectangle(image, (x1, y1 - th - 4), (x1 + tw, y1), box_color, -1)

        
            cv2.putText(
                image,
                label,
                (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.4,
                text_color,
                3,
                cv2.LINE_AA
            )

      
        total_object = counts["object"]
        total_empty = counts["empty"]

        lines = [f"empty: {total_empty}", f"object: {total_object}"]

    
        (tw, th), _ = cv2.getTextSize(max(lines, key=len), cv2.FONT_HERSHEY_SIMPLEX, 2, 2)
        line_height = th + 90
        padding = 40

    
        h, w, _ = image.shape
        box_height = line_height * len(lines) + padding * 2
        box_width = tw + padding * 2
        x1, y1 = w - (box_width*2) - 5, h - (box_height-60) - 5
        x2, y2 = w - 5, h - 5

       
        bg_color = (145, 145, 145)
        cv2.rectangle(image, (x1, y1), (x2, y2), bg_color, -1)

        
        y_text = y1 + padding + th
        for i, line in enumerate(lines):
         
            color = (255, 255, 255)
            if "empty" in line:
                color = self.class_colors["empty"]["text_color"]
            elif "object" in line:
                color = self.class_colors["object"]["text_color"]

            cv2.putText(
                image,
                line,
                (x1 + padding, y_text),
                cv2.FONT_HERSHEY_SIMPLEX,
                3,
                color,
                6,
                cv2.LINE_AA
            )
            y_text += line_height

        return image
