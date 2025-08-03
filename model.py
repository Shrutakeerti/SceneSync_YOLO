# download_model.py
import wget
import os
url = "https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt"
output_dir = "models"
os.makedirs(output_dir, exist_ok=True)
wget.download(url, out=output_dir)
print(" YOLOv8n model downloaded successfully to 'models/'")
