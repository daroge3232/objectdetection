import requests
import streamlit as st
import os

def _post_file(url: str, file):
    try:
        file.seek(0)
        files = {"file": (file.name, file.getvalue())}

        resp = requests.post(url, files=files, timeout=120)
        if resp.status_code == 200:
            data = resp.json()
            st.session_state["last_result"] = data
            return data

        st.error(f"Error {resp.status_code}: {resp.text}")
        return None

    except Exception as e:
        st.error(f"Error de conexión: {e}")
        return None


def detect_image(api_base: str, model: str, file):
    
    url = f"{api_base}/predictimage/predict_v8/"
    #st.info(f"URL de detección de imagen: {url}")
    return _post_file(url, file)


def detect_video(api_base: str, model: str, file):
    url = f"{api_base}/predictVideo/predict_video{model}/"
    return _post_file(url, file)
