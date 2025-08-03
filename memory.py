import json
import os
from datetime import datetime
MEMORY_DB_PATH = "smart_detector_memory/memory_db.json"
os.makedirs("smart_detector_memory", exist_ok=True)
def save_to_memory(label, conf, frame_id, image_path, hint=""):
    memory = []
    if os.path.exists(MEMORY_DB_PATH):
        with open(MEMORY_DB_PATH, "r") as f:
            memory = json.load(f)
    memory.append({
        "object": label,
        "confidence": round(conf, 2),
        "frame_id": frame_id,
        "image_path": image_path,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "location_hint": hint
    })
    with open(MEMORY_DB_PATH, "w") as f:
        json.dump(memory, f, indent=2)
def query_memory(object_name):
    if not os.path.exists(MEMORY_DB_PATH):
        return "Memory is empty."
    with open(MEMORY_DB_PATH, "r") as f:
        memory = json.load(f)
    return [m for m in memory if m['object'] == object_name]
