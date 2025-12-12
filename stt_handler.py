import requests
import base64
from config import Config

class STTHandler:
    def __init__(self):
        self.api_key = Config.GOOGLE_CLOUD_API_KEY
        self.api_url = f"https://speech.googleapis.com/v1/speech:recognize?key={self.api_key}"

    def transcribe_audio(self, audio_data):
        """Transcribe audio data to text using REST API"""
        try:
            # Convert audio bytes to base64
            audio_base64 = base64.b64encode(audio_data).decode('utf-8')

            # Prepare request payload
            # Force English-only transcription with better settings
            request_body = {
                "config": {
                    "encoding": "WEBM_OPUS",  # Specify webm format from browser
                    "languageCode": "en-US",  # Force US English
                    "enableAutomaticPunctuation": True,
                    "model": "latest_long",  # Better for longer phrases
                    "useEnhanced": True,  # Use enhanced model
                    "enableWordTimeOffsets": False
                },
                "audio": {
                    "content": audio_base64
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

                # Extract transcripts
                if 'results' in result and len(result['results']) > 0:
                    transcripts = []
                    for res in result['results']:
                        if 'alternatives' in res and len(res['alternatives']) > 0:
                            transcripts.append(res['alternatives'][0]['transcript'])

                    return " ".join(transcripts) if transcripts else None
                else:
                    print("No transcription results")
                    return None
            else:
                print(f"STT API Error: {response.status_code} - {response.text}")
                return None

        except Exception as e:
            print(f"Error in STT: {e}")
            if 'result' in locals():
                print(f"DEBUG: Full STT Response: {result}")
            return None

    def create_streaming_config(self):
        """Streaming not supported with REST API - use recognize instead"""
        return None
