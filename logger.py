import json
import os
from datetime import datetime

LOG_FILE = "detection_log.json"

def log_detection(label, confidence):
    data = {
        "label": label,
        "confidence": round(confidence, 2),
        "timestamp": datetime.now().isoformat()
    }
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            json.dump([data], f, indent=4)
    else:
        with open(LOG_FILE, "r") as f:
            log_data = json.load(f)

        log_data.append(data)

        with open(LOG_FILE, "w") as f:
            json.dump(log_data, f, indent=4)
