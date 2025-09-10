from TTS.api import TTS

# Voice options mapped to Hugging Face models
VOICE_MODELS = {
    "Lisa": "ibm/tts-lisa-en",
    "Michael": "ibm/tts-michael-en",
    "Allison": "ibm/tts-allison-en"
}

def generate_audio(text, voice="Lisa", filename="echoverse.wav"):
    model_name = VOICE_MODELS.get(voice, "ibm/tts-lisa-en")
    tts = TTS(model_name=model_name, progress_bar=False)
    tts.tts_to_file(text=text, file_path=filename)
    return filename
