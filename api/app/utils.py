import hashlib
import os


def allowed_image(filename: str) -> bool:
    
    if not filename or "." not in filename:
        return False

    allowed_extensions = {".png", ".jpg", ".jpeg", ".gif"}
    ext = os.path.splitext(filename)[1].lower()
    return ext in allowed_extensions


async def get_file_hash(file):
   
    

    return file.filename
