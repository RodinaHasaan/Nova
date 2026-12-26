import json, queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer

DEVICE = None  # or the mic's number from: python -m sounddevice
SIGNS = {"hello", "yes", "no", "please", "thank", "you"}  # starting vocabulary

def perform(word):
    if word in SIGNS:
        print(f"  [sign] {word.upper()}")   # later: move the servos
    else:
        print(f"  (no sign yet for '{word}')")

audio = queue.Queue()
rate = int(sd.query_devices(DEVICE, "input")["default_samplerate"])
rec = KaldiRecognizer(Model("vosk-model-small-en-us-0.15"), rate)

def callback(data, frames, time, status):
    audio.put(bytes(data))

with sd.RawInputStream(samplerate=rate, blocksize=8000, device=DEVICE,
                       dtype="int16", channels=1, callback=callback):
    print("Listening... (Ctrl+C to stop)")
    while True:
        if rec.AcceptWaveform(audio.get()):
            text = json.loads(rec.Result())["text"]
            if text:
                print("You said:", text)
                if "kill program" in text:
                    print("Goodbye!")
                    break
                for word in text.split():
                    perform(word)