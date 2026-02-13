import speech_recognition as sr
import google.generativeai as genai
from dotenv import load_dotenv
import os
from gtts import gTTS

print("Helper module loaded successfully!")

# Load environment variables
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Validate API Key
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)


# ----------------------------
# 🎤 Voice Input Function
# ----------------------------
def voice_input():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.pause_threshold = 1.0
            recognizer.adjust_for_ambient_noise(source, duration=1.5)

            try:
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                print("No speech detected.")
                return ""

        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text

    except Exception as e:
        print(f"Voice input error: {e}")
        return ""


# ----------------------------
# 🔊 Text To Speech Function
# ----------------------------
def text_to_speech(text, filename="speech.mp3"):
    try:
        tts = gTTS(text=text, lang="en")
        tts.save(filename)
    except Exception as e:
        print(f"TTS Error: {e}")


# ----------------------------
# 🤖 LLM Response Function
# ----------------------------
def llm_model_object(user_text):
    if not user_text.strip():
        return "No input detected. Please try speaking again!"

    try:
        model = genai.GenerativeModel("gemini-1.5-flash")

        response = model.generate_content(
            user_text,
            generation_config={
                "temperature": 0.7,
                "max_output_tokens": 500
            }
        )

        if response.text:
            return response.text
        else:
            return "No response generated."

    except Exception as e:
        return f"Gemini API Error: {str(e)}"
