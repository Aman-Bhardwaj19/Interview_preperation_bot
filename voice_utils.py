import streamlit as st
import speech_recognition as sr
import pyttsx3

import io

try:
    engine = pyttsx3.init()
except Exception as e:
    engine = None
    print(f"Failed to initialize Text-to-Speech engine: {e}")

def recognize_speech_from_bytes(audio_bytes):
    """Transcribes raw WAV audio bytes (from mic_recorder) using Google's speech recognition."""
    recognizer = sr.Recognizer()
    try:
        audio_file = io.BytesIO(audio_bytes)
        with sr.AudioFile(audio_file) as source:
            audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data)
        return text
    except sr.UnknownValueError:
        st.warning("Could not understand the recording. Please try again.")
    except sr.RequestError:
        st.error("Speech recognition service unavailable.")
    except Exception as e:
        st.error(f"Transcription error: {str(e)}")
    return ""
def recognize_speech_from_audio(audio_bytes_io):
    """
    Transcribes browser-recorded audio (from st.audio_input) using
    Google's speech recognition. Works both locally and when deployed,
    since the audio is captured client-side in the browser rather than
    via a server-side microphone.
    """
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(audio_bytes_io) as source:
            audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data)
        st.success(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        st.warning("Could not understand the recording. Please try again.")
    except sr.RequestError:
        st.error("Speech recognition service unavailable.")
    except Exception as e:
        st.error(f"Transcription error: {str(e)}")
    return ""


def speak(text):
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            st.error(f"TTS Error: {e}")