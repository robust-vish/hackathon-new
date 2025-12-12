import requests
import base64
from config import Config

class TTSHandler:
    def __init__(self):
        self.api_key = Config.GOOGLE_CLOUD_API_KEY
        self.api_url = f"https://texttospeech.googleapis.com/v1/text:synthesize?key={self.api_key}"

    def synthesize_speech(self, text):
        """Convert text to speech using REST API"""
        try:
            # Prepare request payload
            request_body = {
                "input": {
                    "text": text
                },
                "voice": {
                    "languageCode": Config.TTS_LANGUAGE_CODE,
                    "name": Config.TTS_VOICE_NAME
                },
                "audioConfig": {
                    "audioEncoding": "LINEAR16",
                    "speakingRate": Config.TTS_SPEAKING_RATE,
                    "pitch": Config.TTS_PITCH,
                    "sampleRateHertz": Config.SAMPLE_RATE
                }
            }

            # Make API request
            response = requests.post(
                self.api_url,
                json=request_body,
                headers={'Content-Type': 'application/json'}
            )

            if response.status_code == 200:
                result = response.json()

                # The audio content is already base64 encoded in the response
                if 'audioContent' in result:
                    return result['audioContent']
                else:
                    print("No audio content in response")
                    return None
            else:
                print(f"TTS API Error: {response.status_code} - {response.text}")
                return None

        except Exception as e:
            print(f"Error in TTS: {e}")
            return None

    def synthesize_speech_raw(self, text):
        """Convert text to speech and return raw bytes"""
        try:
            audio_base64 = self.synthesize_speech(text)
            if audio_base64:
                # Decode base64 to get raw audio bytes
                return base64.b64decode(audio_base64)
            return None

        except Exception as e:
            print(f"Error in TTS raw: {e}")
            return None
