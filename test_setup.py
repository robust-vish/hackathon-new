"""
Quick test script to verify the setup is correct
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing package imports...")
    try:
        import flask
        print("✓ Flask installed")
    except ImportError:
        print("✗ Flask not installed")
        return False

    try:
        import flask_socketio
        print("✓ Flask-SocketIO installed")
    except ImportError:
        print("✗ Flask-SocketIO not installed")
        return False

    try:
        from google.cloud import speech
        print("✓ Google Cloud Speech installed")
    except ImportError:
        print("✗ Google Cloud Speech not installed")
        return False

    try:
        from google.cloud import texttospeech
        print("✓ Google Cloud Text-to-Speech installed")
    except ImportError:
        print("✗ Google Cloud Text-to-Speech not installed")
        return False

    try:
        import google.generativeai
        print("✓ Google Generative AI installed")
    except ImportError:
        print("✗ Google Generative AI not installed")
        return False

    try:
        from dotenv import load_dotenv
        print("✓ python-dotenv installed")
    except ImportError:
        print("✗ python-dotenv not installed")
        return False

    return True

def test_env_file():
    """Test if .env file exists and has required variables"""
    print("\nTesting environment configuration...")

    if not os.path.exists('.env'):
        print("✗ .env file not found")
        return False

    print("✓ .env file exists")

    from dotenv import load_dotenv
    load_dotenv()

    gemini_key = os.getenv('GEMINI_API_KEY')
    if gemini_key and gemini_key != 'your_gemini_api_key_here':
        print("✓ GEMINI_API_KEY is configured")
    else:
        print("✗ GEMINI_API_KEY not configured or using placeholder")
        return False

    google_creds = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
    if google_creds:
        if os.path.exists(google_creds):
            print("✓ GOOGLE_APPLICATION_CREDENTIALS file found")
        else:
            print("⚠ GOOGLE_APPLICATION_CREDENTIALS path set but file not found")
            print(f"  Looking for: {google_creds}")
    else:
        print("⚠ GOOGLE_APPLICATION_CREDENTIALS not set (will try default credentials)")

    return True

def test_project_structure():
    """Test if all required files and directories exist"""
    print("\nTesting project structure...")

    required_files = [
        'app.py',
        'config.py',
        'checklist_manager.py',
        'llm_handler.py',
        'stt_handler.py',
        'tts_handler.py',
        'report_generator.py',
        'requirements.txt'
    ]

    required_dirs = [
        'templates',
        'static',
        'static/css',
        'static/js'
    ]

    required_templates = [
        'templates/index.html'
    ]

    required_static = [
        'static/css/style.css',
        'static/js/app.js'
    ]

    all_good = True

    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} not found")
            all_good = False

    for dir in required_dirs:
        if os.path.exists(dir):
            print(f"✓ {dir}/")
        else:
            print(f"✗ {dir}/ not found")
            all_good = False

    for file in required_templates + required_static:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} not found")
            all_good = False

    return all_good

def test_google_credentials():
    """Test if Google Cloud credentials are working"""
    print("\nTesting Google Cloud credentials...")

    try:
        from google.cloud import speech
        client = speech.SpeechClient()
        print("✓ Google Cloud Speech client initialized")
        return True
    except Exception as e:
        print(f"✗ Failed to initialize Google Cloud client: {e}")
        print("\nPossible solutions:")
        print("1. Set GOOGLE_APPLICATION_CREDENTIALS in .env")
        print("2. Or run: gcloud auth application-default login")
        return False

def test_gemini_api():
    """Test if Gemini API key is working"""
    print("\nTesting Gemini API...")

    try:
        from dotenv import load_dotenv
        load_dotenv()

        import google.generativeai as genai
        api_key = os.getenv('GEMINI_API_KEY')

        if not api_key or api_key == 'your_gemini_api_key_here':
            print("✗ GEMINI_API_KEY not configured")
            return False

        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash-exp')

        # Test with a simple prompt
        response = model.generate_content("Say 'Hello, World!' in exactly 2 words.")
        print("✓ Gemini API is working")
        print(f"  Test response: {response.text[:50]}...")
        return True

    except Exception as e:
        print(f"✗ Gemini API test failed: {e}")
        print("\nPossible solutions:")
        print("1. Get API key from: https://makersuite.google.com/app/apikey")
        print("2. Update GEMINI_API_KEY in .env file")
        return False

def main():
    print("="*60)
    print("IndiaMART Voice Agent - Setup Test")
    print("="*60)
    print()

    all_tests_passed = True

    # Test imports
    if not test_imports():
        all_tests_passed = False
        print("\n⚠ Some packages are not installed. Run: pip install -r requirements.txt")

    # Test .env file
    if not test_env_file():
        all_tests_passed = False
        print("\n⚠ Environment configuration incomplete")

    # Test project structure
    if not test_project_structure():
        all_tests_passed = False
        print("\n⚠ Some project files are missing")

    # Test Google credentials (optional)
    try:
        test_google_credentials()
    except Exception as e:
        print(f"⚠ Google credentials test skipped: {e}")

    # Test Gemini API
    try:
        if not test_gemini_api():
            all_tests_passed = False
    except Exception as e:
        print(f"⚠ Gemini API test failed: {e}")
        all_tests_passed = False

    print("\n" + "="*60)
    if all_tests_passed:
        print("✓ All tests passed! You're ready to run the application.")
        print("\nTo start the server, run: python app.py")
        print("Then open: http://localhost:5000")
    else:
        print("✗ Some tests failed. Please fix the issues above.")
        print("\nRefer to README.md for detailed setup instructions.")
    print("="*60)

if __name__ == "__main__":
    main()
