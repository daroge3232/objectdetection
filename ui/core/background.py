import base64
from pathlib import Path

def set_background(image_path: str) -> str:
    """
    Devuelve CSS para establecer un background global en Streamlit.
    Recibe una ruta relativa desde el frontend hacia el archivo real.
    """
    img_path = Path(image_path)

    if not img_path.exists():
        return ""

    with open(img_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    return f"""
        <style>
        .stApp {{
            background: url("data:image/png;base64,{encoded}") !important;
            background-size: cover !important;
            background-attachment: fixed !important;
            background-position: center !important;
        }}
        </style>
    """
