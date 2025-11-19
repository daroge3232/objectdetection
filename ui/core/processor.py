from api_client import detect_image, detect_video


def process_file(api_base: str, model: str, file, mode: str):
    if mode == "Imagen":
        return detect_image(api_base, model, file)
    else:
        return detect_video(api_base, model, file)
