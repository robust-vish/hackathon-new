# Quick Setup Guide for IndiaMART Voice Agent

This guide will help you get the system running in **under 10 minutes**.

## Step 1: Install Python Dependencies (2 minutes)

Open Command Prompt or PowerShell in the project directory:

```bash
cd C:\Users\Indiamart\Desktop\Code\indiamart-voice-agent
pip install -r requirements.txt
```

Wait for all packages to install.

## Step 2: Get Google Cloud Credentials (3 minutes)

### Quick Method - Using gcloud CLI:

If you have gcloud installed:
```bash
gcloud auth application-default login
```

This will open a browser for authentication. Follow the prompts.

### Alternative - Service Account JSON:

1. Visit: https://console.cloud.google.com
2. Create/Select project
3. Enable APIs:
   - Go to "APIs & Services" → "Enable APIs"
   - Search and enable "Cloud Speech-to-Text API"
   - Search and enable "Cloud Text-to-Speech API"
4. Create Service Account:
   - Go to "IAM & Admin" → "Service Accounts"
   - Click "Create Service Account"
   - Name it "voice-agent"
   - Add roles: "Cloud Speech Administrator", "Cloud Text-to-Speech User"
   - Create and download JSON key
5. Save JSON file in project folder as `google-credentials.json`
AIzaSyA4-t2Lsg1GYvqEa9uBDEMwq2pR_SqwwHg

## Step 3: Get Gemini API Key (1 minute)

1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key (starts with "AIza...")

## Step 4: Create .env File (1 minute)

Create a file named `.env` in the project folder with this content:

```
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\Indiamart\Desktop\Code\indiamart-voice-agent\google-credentials.json
GEMINI_API_KEY=AIzaSy...your_key_here
SECRET_KEY=my-secret-key-12345
```

**Important**:
- Replace `AIzaSy...your_key_here` with your actual Gemini API key
- If using gcloud auth, you can skip the `GOOGLE_APPLICATION_CREDENTIALS` line

## Step 5: Run the Application (30 seconds)

```bash
python app.py
```

You should see:
```
Starting IndiaMART Voice Agent Server...
Open http://localhost:5000 in your browser
```

## Step 6: Test the System (2 minutes)

1. Open browser: `http://localhost:5000`
2. Click "Start Call"
3. Allow microphone when prompted
4. Press and hold "Push to Talk" button
5. Say: "Hello, yes I'm available to talk"
6. Release button
7. Listen to AI response

## Quick Test Checklist

Test all features:

- [ ] Start call - AI greets you
- [ ] Voice input - Push to talk works
- [ ] Text input - Type and send message
- [ ] Checklist updates - Progress bars move
- [ ] End call - Report generates

## Common Quick Fixes

### "Module not found"
```bash
pip install flask flask-socketio google-cloud-speech google-cloud-texttospeech google-generativeai python-dotenv eventlet
```

### "Could not access microphone"
- Allow microphone in browser settings
- Check if another app is using microphone

### "Google credentials error"
- Double-check the path in .env file
- Use forward slashes or double backslashes in Windows paths:
  ```
  C:/Users/Indiamart/Desktop/Code/indiamart-voice-agent/google-credentials.json
  OR
  C:\\Users\\Indiamart\\Desktop\\Code\\indiamart-voice-agent\\google-credentials.json
  ```

### "Gemini API error"
- Verify API key is correct (no extra spaces)
- Check if model name is: `gemini-2.0-flash-exp`

## Testing Without Microphone

You can test using text input:
1. Start call
2. Use the text input box instead of Push to Talk
3. Type messages and click Send
4. AI will respond with text and audio

## Minimal Working Example

If you want to test quickly without Google Cloud:

1. Comment out STT/TTS in `app.py`
2. Use text input only
3. This will test the LLM and checklist logic

## Quick Demo Script

Once running, try this conversation:

```
You: "Hi, yes I'm available"
AI: [greets and asks about availability]

You: "The leads I'm receiving are not relevant"
AI: [discusses buybleads] ✓ Checklist updates

You: "My catalogue has 30 products"
AI: [discusses catalogue] ✓ Checklist updates

You: "PNS is working fine"
AI: [discusses PNS] ✓ Checklist updates

You: "I don't use LMS much"
AI: [discusses LMS] ✓ Checklist updates

You: "My rating is 4.3"
AI: [discusses ratings] ✓ Checklist updates

You: "That's all, thank you"
AI: [wraps up]

Click "End Call" → See Report
```

## Verification Checklist

Before demo, verify:

- [ ] Python installed (`python --version`)
- [ ] All packages installed (`pip list`)
- [ ] .env file created with correct paths
- [ ] Google Cloud APIs enabled
- [ ] Gemini API key is valid
- [ ] Port 5000 is available
- [ ] Microphone is working
- [ ] Browser supports WebRTC

## Port Already in Use?

If port 5000 is busy, change it in `app.py`:

```python
socketio.run(app, host='0.0.0.0', port=5001, debug=True)  # Changed to 5001
```

Then open: `http://localhost:5001`

## Performance Tips

For best performance:
- Close unnecessary applications
- Use Chrome or Edge browser
- Ensure stable internet connection
- Use a good quality microphone
- Test in a quiet environment

## Ready to Demo!

Your system is now ready. The complete flow:

1. **Start Call** → AI greets customer
2. **Conversation** → Discuss 5 mandatory topics
3. **Real-time Tracking** → Watch checklist update
4. **End Call** → View comprehensive report

## Next Steps

- Read full README.md for advanced features
- Customize the AI prompt in `llm_handler.py`
- Adjust checklist items in `checklist_manager.py`
- Style the UI in `static/css/style.css`

---

Need help? Check the main README.md for detailed troubleshooting.
