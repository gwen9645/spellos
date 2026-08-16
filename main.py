import speech_recognition as sr
from spells import cast_spell

recognizer = sr.Recognizer()

print("✨ SpellOS Voice Magic ✨")
print("Say a spell...")
print("Examples: Lumina Ascend, Lumina Descend, Sonorus, Awaken")
print()

while True:
    try:
        with sr.Microphone(device_index=0) as source:
            print("🎙️ Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)

        try:
            spell = recognizer.recognize_google(audio)

            print(f"🪄 You said: {spell}")
            cast_spell(spell)

        except sr.UnknownValueError:
            print("🌫️ Spell unclear. Try again.")

        except sr.RequestError:
            print("⚠️ Speech recognition needs an internet connection.")

    except KeyboardInterrupt:
        print("\n✨ SpellOS closing...")
        break
