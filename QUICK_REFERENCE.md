# Quick Reference Card - IndiaMART Voice Agent

## One-Page Reference for Quick Setup and Demo

---

## 🚀 Quick Start (3 Commands)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure .env file (add your API keys)
notepad .env

# 3. Run the application
python app.py
```

Then open: **http://localhost:5000**

---

## 🔑 Required API Keys

### Gemini API Key
- Get from: https://makersuite.google.com/app/apikey
- Add to `.env`: `GEMINI_API_KEY=AIzaSy...`

### Google Cloud Credentials
- Get from: https://console.cloud.google.com
- Download JSON file
- Add to `.env`: `GOOGLE_APPLICATION_CREDENTIALS=path/to/credentials.json`
- Or run: `gcloud auth application-default login`

---

## 📁 Essential Files

| File | Purpose |
|------|---------|
| `app.py` | Main Flask server |
| `config.py` | Configuration |
| `llm_handler.py` | AI conversation logic |
| `checklist_manager.py` | Topic tracking |
| `.env` | API keys (create this!) |
| `templates/index.html` | UI |
| `static/js/app.js` | Frontend logic |

---

## 🎯 5 Mandatory Topics

1. ✅ **Buylead Feedback** - Lead quality and relevance
2. ✅ **Catalogue Discussion** - Product listings
3. ✅ **PNS Service** - Preferred Number Service
4. ✅ **LMS Feedback** - Lead Management System
5. ✅ **Ratings Review** - Seller ratings

---

## 🎤 How to Use

### Start Call
1. Click "📞 Start Call"
2. AI greets you

### Talk (Push-to-Talk)
1. Press and hold "🎤 Push to Talk"
2. Speak your message
3. Release button
4. AI responds

### Type (Alternative)
1. Type message in text box
2. Click Send or press Enter
3. AI responds

### End Call
1. Click "❌ End Call"
2. View report

---

## 💬 Sample Demo Script

```
You: "Yes, I'm available to talk."
AI: [discusses topics]

You: "The buybleads are not very relevant."
→ Checklist #1 updates ✓

You: "My catalogue has 40 products."
→ Checklist #2 updates ✓

You: "PNS is working fine."
→ Checklist #3 updates ✓

You: "I don't use LMS much."
→ Checklist #4 updates ✓

You: "My rating is 4.2 stars."
→ Checklist #5 updates ✓

You: "That's all, thank you!"

Click "End Call" → See Report Card
```

---

## 📊 Report Metrics

- **Completion %**: Topics covered / 5
- **Quality Score**: 1-5 scale
  - 4.5-5.0 = Excellent
  - 3.5-4.4 = Good
  - 2.5-3.4 = Fair
  - <2.5 = Needs Improvement

---

## 🛠️ Troubleshooting Commands

```bash
# Test setup
python test_setup.py

# Check Python version
python --version

# Reinstall packages
pip install -r requirements.txt --upgrade

# Check if port is free
netstat -ano | findstr :5000

# Kill process on port 5000 (if needed)
taskkill /PID <PID> /F
```

---

## ⚙️ Configuration (.env file)

```env
GOOGLE_APPLICATION_CREDENTIALS=C:/path/to/credentials.json
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXX
SECRET_KEY=your-secret-key
```

---

## 🔧 Common Fixes

### "Module not found"
```bash
pip install flask flask-socketio google-cloud-speech google-cloud-texttospeech google-generativeai python-dotenv eventlet
```

### "Could not access microphone"
- Allow microphone in browser
- Check if another app is using it

### "Google credentials error"
- Check path in .env is correct
- Use forward slashes: `C:/Users/...`
- Or run: `gcloud auth application-default login`

### "Gemini API error"
- Verify API key is correct
- Check model name: `gemini-2.0-flash-exp`

### "Port 5000 already in use"
Change port in `app.py`:
```python
socketio.run(app, port=5001)
```

---

## 📦 Dependencies

```
flask
flask-socketio
google-cloud-speech
google-cloud-texttospeech
google-generativeai
python-dotenv
eventlet
```

---

## 🌐 API Endpoints (WebSocket Events)

| Event | Purpose |
|-------|---------|
| `start_call` | Initialize call |
| `audio_data` | Send voice input |
| `text_message` | Send text input |
| `agent_response` | Receive AI reply |
| `checklist_update` | Update checklist UI |
| `end_call` | Generate report |

---

## 💰 Cost Per Call (30 minutes)

| Service | Cost |
|---------|------|
| Google STT | $0.12 |
| Google TTS | $0.04 |
| Gemini API | Free |
| **Total** | **$0.16** |

**Free Tier Limits:**
- STT: 60 min/month
- TTS: 1M chars/month
- Gemini: 15 RPM, 1500 RPD

---

## 📱 Browser Compatibility

✅ Chrome (Recommended)
✅ Edge
✅ Firefox
✅ Safari (may need HTTPS)

---

## 🎨 UI Features

- Real-time conversation display
- Live checklist tracking
- Progress bars for each topic
- Completion percentage badge
- Push-to-talk button
- Text input alternative
- Modal report viewer
- JSON report download

---

## 🔒 Security Notes

- Never commit .env file
- Keep API keys secure
- Use HTTPS in production
- Implement authentication
- Rotate keys regularly

---

## 📖 Documentation Files

| File | Description |
|------|-------------|
| `README.md` | Complete documentation |
| `SETUP_GUIDE.md` | Quick setup (10 min) |
| `DEMO_GUIDE.md` | Demo instructions |
| `PROJECT_SUMMARY.md` | Technical overview |
| `QUICK_REFERENCE.md` | This file |

---

## 🎯 Key Demo Points

1. **Real-time Tracking** - Checklist updates as you talk
2. **Natural Conversation** - AI sounds human
3. **Automatic Reporting** - Quality metrics generated
4. **Production Ready** - Scalable architecture
5. **Cost Effective** - $0.16 per call

---

## 🚨 Emergency Demo Backup

If voice fails during demo:
1. Switch to text input immediately
2. Say: "System supports text input for testing"
3. Continue demo with typing
4. All features still work!

---

## 📞 Support

**Issues?** Check:
1. This quick reference
2. README.md
3. Browser console (F12)
4. Python terminal output
5. test_setup.py results

---

## ✅ Pre-Demo Checklist

- [ ] `python app.py` running
- [ ] Browser at localhost:5000
- [ ] Microphone connected
- [ ] Audio output working
- [ ] .env configured
- [ ] Internet connection stable

---

## 🎓 Key Terms

- **STT**: Speech-to-Text
- **TTS**: Text-to-Speech
- **LLM**: Large Language Model
- **PNS**: Preferred Number Service
- **LMS**: Lead Management System
- **VAD**: Voice Activity Detection
- **WebSocket**: Real-time communication

---

## 🔗 Useful Links

- Gemini API: https://makersuite.google.com/app/apikey
- Google Cloud: https://console.cloud.google.com
- Flask Docs: https://flask.palletsprojects.com/
- Socket.IO: https://socket.io/

---

**Print this page and keep it handy during your demo!** 📄

---

**Last Updated**: Project Creation Date
**Version**: 1.0
**Status**: Production Ready ✅
