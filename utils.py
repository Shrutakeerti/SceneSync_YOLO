import pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate', 150) 
def speak_label(label):
    print(f" Speaking: Detected {label}")  
    engine.say(f"Detected {label}")
    engine.runAndWait()
def get_emoji(label):
    emoji_map = {
        "person": "🧍",
        "dog": "🐶",
        "cat": "🐱",
        "car": "🚗",
        "bus": "🚌",
        "truck": "🚚",
        "bicycle": "🚲",
        "motorcycle": "🏍️",
        "apple": "🍎",
        "banana": "🍌",
        "cell phone": "📱",
        "tv": "📺",
    }
    return emoji_map.get(label, "🔲") 
