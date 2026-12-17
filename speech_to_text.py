import speech_recognition as sr

recognizer = sr.Recognizer()

print("Voice to Text Converter")
print("Bolna shuru karein...")

while True:
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)

        text = recognizer.recognize_google(audio)

        print("You said:", text)

        if text.lower() in ["exit", "stop", "quit"]:
            print("Program stopped.")
            break

    except sr.UnknownValueError:
        print("Voice samajh nahi aayi. Dobara bolen.")

    except sr.RequestError as e:
        print("Speech recognition service error:", e)

    except KeyboardInterrupt:
        print("\nProgram stopped.")
        break