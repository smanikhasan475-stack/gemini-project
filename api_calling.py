import google.generativeai as genai
from dotenv import load_dotenv
from gtts import gTTS
import os, io

# Load env
load_dotenv()

apiKey = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=apiKey)

# -----------------------
# Note Generator
# -----------------------
def note(image):
    prompt = """
Summarize the picture in notes within 100 words.
Use proper markdown formatting for sections.
Add final answer/summary at the end.
"""

    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content([image, prompt])
    return response.text


# -----------------------
# Audio Generator
# -----------------------
def Audio_Transcription(text):
    speech = gTTS(text=text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer


# -----------------------
# Quiz Generator
# -----------------------
def quiz(image, difficulty):
    prompt = f"""
Generate 3 quizzes based on {difficulty} difficulty.
Use markdown formatting for options.
"""

    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content([image, prompt])
    return response.text