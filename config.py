import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')

    # Google Cloud Configuration (using API Key)
    GOOGLE_CLOUD_API_KEY = os.getenv('GOOGLE_CLOUD_API_KEY')

    # Gemini Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    GEMINI_MODEL = 'gemini-2.0-flash-exp'  # Alternative: 'gemini-1.5-flash' if 2.0 not available

    # Audio Configuration
    SAMPLE_RATE = 16000
    AUDIO_CHUNK_SIZE = 1024

    # STT Configuration
    STT_LANGUAGE_CODE = 'en-IN'
    STT_ALTERNATIVE_LANGUAGE_CODES = ['hi-IN']

    # TTS Configuration
    TTS_LANGUAGE_CODE = 'en-IN'
    TTS_VOICE_NAME = 'en-IN-Standard-D'  # Female voice
    TTS_SPEAKING_RATE = 1.0
    TTS_PITCH = 0.0
