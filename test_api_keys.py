"""
Quick test script to verify API keys are working
"""

import os
from dotenv import load_dotenv
import requests

# Load environment variables
load_dotenv()

def test_google_cloud_api_key():
    """Test Google Cloud API key with Text-to-Speech"""
    print("\n" + "="*60)
    print("Testing Google Cloud API Key (STT & TTS)")
    print("="*60)

    api_key = os.getenv('GOOGLE_CLOUD_API_KEY')

    if not api_key or api_key == 'your_google_cloud_api_key_here':
        print("❌ GOOGLE_CLOUD_API_KEY not configured in .env file")
        return False

    print(f"✓ API Key found: {api_key[:20]}...")

    # Test with a simple TTS request
    url = f"https://texttospeech.googleapis.com/v1/text:synthesize?key={api_key}"

    request_body = {
        "input": {"text": "Hello"},
        "voice": {"languageCode": "en-US", "name": "en-US-Standard-A"},
        "audioConfig": {"audioEncoding": "MP3"}
    }

    try:
        print("\nTesting API connection...")
        response = requests.post(url, json=request_body, timeout=10)

        if response.status_code == 200:
            print("✅ SUCCESS! Google Cloud API key is working!")
            print("   - Text-to-Speech API: Working ✓")
            print("   - Speech-to-Text API: Should work with same key ✓")
            return True
        else:
            print(f"❌ FAILED! Status code: {response.status_code}")
            print(f"   Error: {response.text}")
            print("\nPossible issues:")
            print("   1. API key might be incorrect")
            print("   2. Text-to-Speech API not enabled in your project")
            print("   3. Billing not set up properly")
            return False

    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

def test_gemini_api_key():
    """Test Gemini API key"""
    print("\n" + "="*60)
    print("Testing Gemini API Key (LLM)")
    print("="*60)

    api_key = os.getenv('GEMINI_API_KEY')

    if not api_key or api_key == 'your_gemini_api_key_here':
        print("❌ GEMINI_API_KEY not configured in .env file")
        print("   Get it from: https://makersuite.google.com/app/apikey")
        return False

    print(f"✓ API Key found: {api_key[:20]}...")

    try:
        import google.generativeai as genai

        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash-exp')

        print("\nTesting API connection...")
        response = model.generate_content("Say 'Hello World' in exactly 2 words.")

        print("✅ SUCCESS! Gemini API key is working!")
        print(f"   Test response: {response.text[:100]}")
        return True

    except Exception as e:
        print(f"❌ FAILED! Error: {e}")
        print("\nPossible issues:")
        print("   1. API key might be incorrect")
        print("   2. Model 'gemini-2.0-flash-exp' not available")
        print("   3. Rate limit exceeded")
        return False

def main():
    print("\n" + "="*60)
    print("IndiaMART Voice Agent - API Key Verification")
    print("="*60)

    google_ok = test_google_cloud_api_key()
    gemini_ok = test_gemini_api_key()

    print("\n" + "="*60)
    print("Summary")
    print("="*60)

    if google_ok and gemini_ok:
        print("✅ All API keys are working! You're ready to run the app!")
        print("\nNext step: Run the application")
        print("   python app.py")
    elif google_ok:
        print("⚠ Google Cloud API working, but Gemini API needs configuration")
        print("\nTo fix:")
        print("   1. Get Gemini API key: https://makersuite.google.com/app/apikey")
        print("   2. Add it to .env file: GEMINI_API_KEY=your_key_here")
    elif gemini_ok:
        print("⚠ Gemini API working, but Google Cloud API needs configuration")
        print("\nTo fix:")
        print("   1. Check your Google Cloud API key")
        print("   2. Ensure Text-to-Speech and Speech-to-Text APIs are enabled")
        print("   3. Verify billing is set up")
    else:
        print("❌ Both API keys need configuration")
        print("\nPlease check your .env file and API keys")

    print("="*60)

if __name__ == "__main__":
    main()
