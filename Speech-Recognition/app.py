import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak now...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)

    print("\nRecognized Text:")
    print(text)

except Exception as e:
    print("Error:", e)