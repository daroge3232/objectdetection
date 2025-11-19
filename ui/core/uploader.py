import streamlit as st

def upload_multiple():
    return st.file_uploader(
        "Arrastra archivos",
        type=["jpg", "jpeg", "png", "mp4", "mov"],
        accept_multiple_files=True
    )
