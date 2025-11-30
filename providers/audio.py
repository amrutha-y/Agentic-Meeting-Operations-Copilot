import os
from loguru import logger

def audio_to_text_local(filepath):
    """
    Attempts local transcription using:
    - Whisper (if installed)
    - SpeechRecognition + Pocketsphinx (if installed)
    Otherwise returns None.
    """

    # Try Whisper
    try:
        import whisper
        model = whisper.load_model("small")
        result = model.transcribe(filepath)
        logger.info("Transcribed using Whisper.")
        return result.get("text", "").strip()
    except Exception as e:
        logger.debug(f"Whisper unavailable: {e}")

    # Try SpeechRecognition + Pocketsphinx
    try:
        import speech_recognition as sr
        rec = sr.Recognizer()
        with sr.AudioFile(filepath) as src:
            audio = rec.record(src)
        try:
            text = rec.recognize_sphinx(audio)
            logger.info("Transcribed using Pocketsphinx.")
            return text
        except Exception as e:
            logger.debug(f"Pocketsphinx failed: {e}")
    except Exception as e:
        logger.debug(f"SpeechRecognition unavailable: {e}")

    return None
