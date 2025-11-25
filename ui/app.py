import streamlit as st
from PIL import Image
import base64
import requests
import os
import streamlit.components.v1 as components

from core.style_loader import load_css

from core.api_client import detect_image, detect_video
from core.history import list_history_files
from core.background import set_background
from core.settings import API_BASE_URL, API_BASE_DOCKER, API_BASE_EC2

API_BASE = API_BASE_URL

# -------------------------
# AGREGADO PARA RESET
# -------------------------
if "results" not in st.session_state:
    st.session_state["results"] = []

if "last_mode" not in st.session_state:
    st.session_state["last_mode"] = None
# -------------------------

st.set_page_config(page_title="Detector", layout="wide")
st.markdown(set_background("assets/dark_grid.png"), unsafe_allow_html=True)

st.title("Detector de Productos (YOLO)")

mode = st.radio("Tipo de archivo", ["Imagen", "Video"])

# -------------------------
# RESET AUTOMÁTICO AL CAMBIAR MODO
# -------------------------
if st.session_state["last_mode"] != mode:
    st.session_state["last_mode"] = mode
    st.session_state["results"] = []
# -------------------------

model = st.selectbox("Modelo", ["v8", "v11"])

# Key dependiente del modo para forzar un nuevo uploader al cambiar de modo
files = st.file_uploader(
    "Sube archivos",
    type=["jpg", "png", "jpeg", "mp4", "mov"],
    accept_multiple_files=True,
    key=f"uploaded_files_{mode}"     # <-- Cambio: key distinta por modo
)

if files and st.button("Procesar archivos"):
    queue = list(files)
    total = len(queue)

    progress_bar = st.progress(0.0)
    progress_text = st.empty()

    for idx, file in enumerate(queue):
        pct = (idx + 1) / total
        progress_bar.progress(pct)
        progress_text.write(f"Procesando {idx+1}/{total}: {file.name}")

        if mode == "Imagen":
            if file.type.startswith("image"):
                data = detect_image(API_BASE, model, file)
                if data and "saved_image" in data:
                    filename = os.path.basename(data["saved_image"])
                    img_url = f"{API_BASE}/predictimage/outputs/{filename}"
                    try:
                        r = requests.get(img_url, timeout=10)
                        if r.status_code == 200:
                            encoded = base64.b64encode(r.content).decode()
                            data_url = "data:image/jpeg;base64," + encoded
                            st.session_state["results"].append(
                                {"type": "image", "url": data_url, "name": file.name}
                            )
                    except:
                        st.error(f"No se pudo cargar la imagen {file.name}")
            else:
                st.error(f"{file.name} no es una imagen válida.")
        else:
                if file.type.startswith("video"):

                        with st.spinner(f"Procesando video {file.name}, por favor espera..."):
                            data = detect_video(API_BASE, model, file)

                        if data and "output_video_url" in data:
                            video_url = f"{API_BASE_EC2}{data['output_video_url']}"
                            st.info(f"URL: {video_url}")
                            st.markdown(
                                f"""
                                <video style="width:100%; border-radius: 10px;" controls>
                                    <source src="{video_url}" type="video/mp4">
                                </video>
                                """,
                                unsafe_allow_html=True
                            )
                        else:
                            st.error(f"Error procesando video {file.name}")
                else:
                        st.error(f"{file.name} no es un video válido.")


    progress_bar.empty()
    progress_text.empty()

if st.session_state["results"]:
    items = st.session_state["results"][-10:]
    html = """
    <html>
    <head>
    <style>
    .mosaic-container {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
        gap: 10px;
        margin-top: 20px;
    }
    .mosaic-item {
        position: relative;
        overflow: hidden;
        border-radius: 8px;
        transition: transform 0.25s ease-in-out;
    }
    .mosaic-item img, .mosaic-item video {
        width: 100%;
        cursor: zoom-in;
        transition: transform 0.25s ease-in-out;
    }
    .mosaic-item:hover { transform: scale(1.05); z-index: 2; }
    .mosaic-item:hover img, .mosaic-item:hover video { transform: scale(1.15); }

    #lightbox-modal {
        display: none;
        position: fixed;
        z-index: 9999;
        padding-top: 40px;
        left: 0;
        top: 0;
        width: 100%;
        height: 100%;
        background-color: rgba(0,0,0,0.85);
        text-align: center;
    }
    #lightbox-modal img, #lightbox-modal video {
        margin-top: 40px;
        max-width: 90%;
        max-height: 90%;
        border-radius: 10px;
        box-shadow: 0 0 25px black;
    }
    .close-btn {
        position: absolute;
        top: 25px;
        right: 40px;
        font-size: 40px;
        color: white;
        cursor: pointer;
    }
    </style>
    </head>
    <body>
    <div class="mosaic-container">
    """

    for item in items:
        if item["type"] == "image":
            html += f"""
            <div class='mosaic-item'>
                <img src='{item['url']}' onclick="openLightbox('image', '{item['url']}')">
            </div>
            """
        else:
            html += f"""
            <div class='mosaic-item'>
                <video controls onclick="openLightbox('video', '{item['url']}')">
                    <source src='{item['url']}' type='video/mp4'>
                </video>
            </div>
            """

    html += """
    </div>

    <div id="lightbox-modal" onclick="closeLightbox()">
        <span class="close-btn">&times;</span>
        <img id="modal-img" src="">
        <video id="modal-video" controls style="display:none;"></video>
    </div>

    <script>
    function openLightbox(type, src) {
        if(type === 'image'){
            document.getElementById("modal-img").src = src;
            document.getElementById("modal-img").style.display = "block";
            document.getElementById("modal-video").style.display = "none";
        } else {
            document.getElementById("modal-video").src = src;
            document.getElementById("modal-video").style.display = "block";
            document.getElementById("modal-img").style.display = "none";
        }
        document.getElementById("lightbox-modal").style.display = "block";
    }
    function closeLightbox() {
        document.getElementById("lightbox-modal").style.display = "none";
        document.getElementById("modal-video").pause();
    }
    </script>

    </body>
    </html>
    """

    components.html(html, height=900, scrolling=True)

st.sidebar.markdown(
    """
    <style>
    .sidebar-content {
        background: rgba(20, 20, 20, 0.35);
        padding: 10px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown('<div class="sidebar-content">', unsafe_allow_html=True)
st.sidebar.subheader("Historial de ZIPs")

zip_files = list_history_files()

if not zip_files:
    st.sidebar.write("No hay archivos ZIP generados aún.")
else:
    for filename in zip_files:
        full_path = os.path.join("history_zips", filename)
        with open(full_path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()

        st.sidebar.download_button(
            label=f"⬇️ Descargar {filename}",
            data=b64,
            file_name=filename,
            mime="application/zip"
        )

st.sidebar.markdown('</div>', unsafe_allow_html=True)
