import os
import shutil
import streamlit as st

HISTORY_DIR = "history_zips"
os.makedirs(HISTORY_DIR, exist_ok=True)

def get_zip_history():
    return st.session_state.get("zip_history", [])

def add_zip_to_history(zip_path: str, max_items: int = 10):
    """Guarda un archivo ZIP dentro del historial."""
    if not os.path.isfile(zip_path):
        return

    name = os.path.basename(zip_path)
    dest = os.path.join(HISTORY_DIR, name)

    shutil.copy(zip_path, dest)

    files = sorted(
        os.listdir(HISTORY_DIR),
        key=lambda f: os.path.getmtime(os.path.join(HISTORY_DIR, f))
    )

    excess = len(files) - max_items
    if excess > 0:
        for old in files[:excess]:
            os.remove(os.path.join(HISTORY_DIR, old))


def list_history_files():
    """Lista los ZIPs del historial."""
    if not os.path.isdir(HISTORY_DIR):
        return []
    return sorted(
        os.listdir(HISTORY_DIR),
        key=lambda f: os.path.getmtime(os.path.join(HISTORY_DIR, f)),
        reverse=True
    )
