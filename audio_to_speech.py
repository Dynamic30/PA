import speech_recognition as sr # type:ignore


def audio_to_text():
    text =""
    r = sr.Recognizer()

    with sr.Microphone() as s:
        print("Speak")
        try:
            audio = r.listen(s, timeout=3,phrase_time_limit=10)
        except Exception:
            print("No audio Detected")

    try:
        if audio is not None:
            text = r.recognize_google(audio)
            print(f"Text: {text}")
    except Exception as e:
        print("No audio detected")

    with open("text.txt","w") as f:
        f.write(text)
