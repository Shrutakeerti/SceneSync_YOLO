import json
from collections import Counter
import os
def generate_summary(log_file="detection_log.json", summary_file="detection_summary.txt"):
    if not os.path.exists(log_file):
        print("⚠ No detections found. Log file does not exist.")
        return
    with open(log_file, 'r') as f:
        data = json.load(f)
    if not data:
        print(" Log file is empty.")
        return
    labels = [entry["label"] for entry in data]
    confidences = [entry["confidence"] for entry in data]
    counter = Counter(labels)
    total = len(labels)
    unique_classes = set(labels)
    top3 = counter.most_common(3)
    summary_lines = [
        f"Detection Summary",
        f"-----------------------",
        f"Total detections: {total}",
        f"Unique object classes: {', '.join(unique_classes)}",
        f"Top 3 most frequent objects:",
    ]
    for label, count in top3:
        summary_lines.append(f"  - {label}: {count} times")
    summary_lines += [
        f"Confidence Scores:",
        f"  - Min: {min(confidences)}",
        f"  - Max: {max(confidences)}",
        f"  - Avg: {round(sum(confidences)/total, 2)}"
    ]
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(summary_lines))
    print(f" Summary saved to {summary_file}")
