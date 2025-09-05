# audio_interface.py
import speech_recognition as sr
from gtts import gTTS
import os
from playsound3 import playsound # Use playsound3 since the original failed to install

def listen_for_command():
    """
    Listens for a voice command using the microphone and Google Speech Recognition.
    Returns the recognized text or an empty string on error.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something...")
        try:
            # Adjust for ambient noise to improve accuracy
            r.adjust_for_ambient_noise(source)
            # Listen for a command with a timeout
            audio = r.listen(source, timeout=5)
            # Use Google's API to recognize the speech
            text = r.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except (sr.WaitTimeoutError, sr.UnknownValueError) as e:
            print(f"[ERROR] Could not understand audio or timed out: {e}")
            return ""
        except sr.RequestError as e:
            print(f"[ERROR] Could not request results from Google Speech Recognition service; {e}")
            return ""
        except Exception as e:
            print(f"[ERROR] An unexpected error occurred in audio input: {e}")
            return ""


def speak_response(text):
    """
    Converts a text string to speech using gTTS, saves it, plays it back, and then deletes the file.
    """
    try:
        if not text:
            print("[INFO] No text to speak.")
            return

        audio_file = "response.mp3"
        print(f"[TTS] Converting text to speech: '{text}'")
        
        # Use gTTS to create the audio file
        tts = gTTS(text, lang='en')
        tts.save(audio_file)
        
        # Play the audio file using playsound, which will block until playback is complete
        playsound(audio_file)
        
        # Clean up the generated audio file
        os.remove(audio_file)
        print("[TTS] Audio file removed.")

    except Exception as e:
        print(f"[ERROR] An error occurred during TTS playback: {e}")