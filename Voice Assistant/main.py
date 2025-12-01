import google.generativeai as genai
import pyttsx3
import speech_recognition as sr

# Configuration of Google Gen AI
GOOGLE_API_KEY = "TYPE YOUR GOOGLE AI STUDIO API KEY HERE"
genai.configure(api_key=GOOGLE_API_KEY)

model_name = "models/gemini-flash-latest"  # Works with your API key
model = genai.GenerativeModel(model_name)
print("Using model:", model_name)

# Text-to-Speech
def init_tts():
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    engine.setProperty("rate", 180)
    return engine

# Speech Recognizer
def init_recognizer():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
    return r

# AI Response 
def ai_reply(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"AI error: {str(e)}"

# MAIN
if __name__ == "__main__":
    engine = init_tts()
    recognizer = init_recognizer()

    print("Voice Assistant Ready!")
    engine.say("Hello, I am your Google AI assistant. How can I help you today?")
    engine.runAndWait()

    voice_mode = False

    while True:
        if not voice_mode:
            user_input = input("You (Text): ").strip().lower()

            if user_input in ["exit", "quit"]:
                engine.say("Goodbye!")
                engine.runAndWait()
                break

            if "voice mode" in user_input:
                voice_mode = True
                engine.say("Voice mode activated. Speak now.")
                engine.runAndWait()
                continue

            reply = ai_reply(user_input)
            print("Assistant:", reply)
            engine.say(reply)
            engine.runAndWait()
        else:
            print("Listening...")
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source)
            try:
                user_voice = recognizer.recognize_google(audio, language="en-in")
                print("You (Voice):", user_voice)
                reply = ai_reply(user_voice)
                print("Assistant:", reply)
                engine.say(reply)
                engine.runAndWait()
            except sr.UnknownValueError:
                print("Didn't catch that.")
            except sr.RequestError:
                print("Speech recognition failed.")
            voice_mode = False
