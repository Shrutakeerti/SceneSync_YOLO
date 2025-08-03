#  Real-Time Object Detection with Emojis & Text-to-Speech (TTS)

This project performs real-time object detection using YOLOv8 and enhances it with:
-  Visual feedback: Emoji + Label overlays
-  Audio feedback: Text-to-speech announcements
-  Class filtering: Detect only the objects you care about (via a simple config file)

>  Fun, interactive, and extendable — great for demos, educational tools, or accessibility use cases!

---
##  Features

-  Detects objects using [YOLOv8](https://github.com/ultralytics/ultralytics)
- Announces detected classes using `pyttsx3` TTS
-  Shows corresponding emojis on the live webcam feed
-  Easily change the target objects via `priority.yaml`

---

##  Project Structure

.
├── detect.py               # Main detection pipeline
├── priority.yaml           #  YAML config to select objects for TTS
├── config.yaml             #  General configuration settings
├── utils.py                #  TTS & Emoji map logic
├── logger.py               # Logging utilities
├── memory.py               #  Memory buffer to avoid repeated TTS
├── model.py                #  YOLOv8 model loading
├── report.py               #  Detection summaries and report gen
├── detection_log.json      #  Raw detection log
├── detection_summary.txt   #  Human-readable summary
├── requirements.txt        #  Python dependencies
├── image.png               #  Sample output
└── readme.md               #  You're here!



---

##  Requirements

Install dependencies using pip:

```bash
pip install -r requirements.txt
```

```
Contents of requirements.txt:

nginx
Copy
Edit
ultralytics
pyttsx3
opencv-python
PyYAML
Install TTS engine dependencies (Linux only):

sudo apt install espeak  # for Linux
```

## How to Run
```
Simply execute:
python detect.py
This will:
Firstly the tts converts the detection into speech  

Detect objects using YOLOv8

Show emojis on screen

Speak names of objects listed in priority.yaml
```

## Customization

Choose Which Objects to Announce
Edit the priority.yaml file to set which classes should trigger text-to-speech:

priority_classes:
  - person
  - dog
  - apple
  - cell phone
 Only objects listed here will be spoken out loud.

## 📸 Example Output

| Label  | Emoji | TTS Message          |
|--------|-------|----------------------|
| person | 🧍    | "Detected person"    |
| dog    | 🐶    | "Detected dog"       |
| apple  | 🍎    | "Detected apple"     |
| tv     | 📺    | (Silent by default)  |


## Author 
Shrutakeerti Datta