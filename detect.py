import cv2
import yaml
import os
import json
from datetime import datetime
from ultralytics import YOLO
from utils import speak_label
from logger import log_detection
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from collections import defaultdict
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)
priority_classes = set()
try:
    with open('priority.yaml', 'r') as f:
        priority_classes = set(yaml.safe_load(f).get("high_priority", []))
except FileNotFoundError:
    print("yaml not found")
model = YOLO(config['model_path'])
image_path = "image.png"
img_bgr = cv2.imread(image_path)
if img_bgr is None:
    raise FileNotFoundError(f" Image not found: {image_path}")
results = model(img_bgr)[0]
conf_threshold = config['conf_threshold']
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
img_pil = Image.fromarray(img_rgb)
draw = ImageDraw.Draw(img_pil)
try:
    font = ImageFont.truetype("DejaVuSans.ttf", 20)
except:
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)
timestamp = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
img_filename = f"output_{timestamp}.jpg"
report_filename = f"report_{timestamp}.txt"
json_path = os.path.join(output_dir, "detection_history.json")
analytics_path = os.path.join(output_dir, "summary.json")
class_counts = defaultdict(int)
heatmap = np.zeros_like(img_bgr[:, :, 0], dtype=np.float32)
report_lines = [f"📌 Detection Report — {timestamp}\n", "-" * 50]
history_data = []
class_colors = {}
for box in results.boxes:
    cls_id = int(box.cls[0])
    conf = float(box.conf[0])
    if conf < conf_threshold:
        continue
    label = model.names[cls_id]
    coords = box.xyxy[0].cpu().numpy().astype(int)
    x1, y1, x2, y2 = coords
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    class_counts[label] += 1
    heatmap[cy-2:cy+2, cx-2:cx+2] += 1.0
    color = "green" if label in priority_classes else "red"
    class_colors[label] = color
    draw.rectangle([x1, y1, x2, y2], outline=color, width=2)
    draw.text((x1, y1 - 25), f"{label} ({conf:.2f})", font=font, fill="yellow")
    log_detection(label, conf)
    if label in priority_classes:
        speak_label(label)
    report_lines.append(f"{label} detected with {conf:.2f} confidence at [{x1},{y1},{x2},{y2}]")
    history_data.append({
        "label": label,
        "confidence": round(conf, 2),
        "coords": [int(x1), int(y1), int(x2), int(y2)],
        "timestamp": timestamp
    })
report_lines.append("\nObject Count Summary:")
for cls, count in class_counts.items():
    report_lines.append(f" - {cls}: {count}")
top_classes = sorted(class_counts.items(), key=lambda x: x[1], reverse=True)[:3]
with open(analytics_path, "w", encoding="utf-8") as f:
    json.dump({
        "timestamp": timestamp,
        "top_3_classes": top_classes,
        "total_objects": sum(class_counts.values())
    }, f, indent=2)
report_path = os.path.join(output_dir, report_filename)
with open(report_path, "w", encoding="utf-8") as f:
    f.write("\n".join(report_lines))
if os.path.exists(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        existing = json.load(f)
else:
    existing = []
existing.extend(history_data)
existing = existing[-500:]  
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(existing, f, indent=2)
draw.text((10, 10), f" {timestamp}", font=font, fill="cyan")
legend_y = 30
for cls, color in class_colors.items():
    draw.rectangle([10, legend_y, 30, legend_y + 20], fill=color)
    draw.text((35, legend_y), cls, font=font, fill="white")
    legend_y += 25
img_bgr_out = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
output_img_path = os.path.join(output_dir, img_filename)
cv2.imwrite(output_img_path, img_bgr_out)
border = "=" * 60
print(f"\n{border}")
print(f" Detection Complete")
print(f"Image Saved: {output_img_path}")
print(f" Report Saved: {report_path}")
print(f" History Updated: detection_history.json")
print(f" Summary Created: summary.json")
print(f"{border}\n")
