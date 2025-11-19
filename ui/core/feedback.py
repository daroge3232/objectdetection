import json
import os
import time

FEEDBACK_DIR = "feedback"
os.makedirs(FEEDBACK_DIR, exist_ok=True)


def save_feedback_locally(stars: int, text: str, file_name: str, result: dict | None):
    entry = {
        "stars": stars,
        "comment": text,
        "file_name": file_name,
        "result": result,
        "timestamp": int(time.time())
    }

    name = f"feedback_{int(time.time())}.json"
    path = os.path.join(FEEDBACK_DIR, name)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(entry, f, indent=2, ensure_ascii=False)

    return True


# OPCIONAL — endpoint remoto
"""
import requests

def send_feedback_to_api(api_base: str, stars: int, text: str, file_name: str, result: dict | None):
    payload = { ... }

    try:
        resp = requests.post(f"{api_base}/feedback", json=payload)
        return resp.status_code in (200, 201)
    except:
        return False
"""
