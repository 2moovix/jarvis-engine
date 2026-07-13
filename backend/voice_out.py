import pyttsx3
import re
import threading
import queue

engine = pyttsx3.init()
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)

speech_queue = queue.Queue()
is_running = False


def clean(text):
    text = re.sub(r"[*_#]", "", text)
    return text.replace("\n", " ")


def _worker():
    global is_running

    while True:
        text = speech_queue.get()

        if text is None:
            break

        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("Voice error:", e)

        speech_queue.task_done()

    is_running = False


def speak(text):
    global is_running

    text = clean(text)

    print("🤖", text)

    speech_queue.put(text)

    if not is_running:
        is_running = True
        t = threading.Thread(target=_worker, daemon=True)
        t.start()