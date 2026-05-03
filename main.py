import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

can = 3

seviyeye_gore_kelimeler = {
    "kolay": ["cat", "dog", "apple", "milk", "sun"],
    "orta": ["banana", "school", "friend", "window", "yellow"],
    "zor": ["tecnology", "universty", "knolige", "pronansiation", "imagination"]
}

print("Seviye seç: kolay / orta / zor")
seviye = input("Seviyen: ").lower()

while seviye not in seviyeye_gore_kelimeler:
    print("Geçersiz seviye! Tekrar dene.")
    seviye = input("Seviyen: ").lower()

duration = 5
sample_rate = 44100

recognizer = sr.Recognizer()

print("🎮 Oyun başladı! 3 hakkın var.")

while can > 0:
    kelime = random.choice(seviyeye_gore_kelimeler[seviye])
    print(f"\nSöylemen gereken kelime: {kelime}")

    print("Şimdi konuş...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-EN").lower()
        print("Senin söylediğin:", text)

        if kelime in text:
            print("✅ Doğru!")
        else:
            can -= 1
            print(f"❌ Yanlış! Kalan can: {can}")

    except sr.UnknownValueError:
        can -= 1
        print(f"❌ Anlaşılamadı! Kalan can: {can}")

    except sr.RequestError as e:
        print(f"Hizmet hatası: {e}")
        break

print("\n💀 Oyun bitti!")