# IndiaMART Voice Agent - Welcome Feedback Call System

An AI-powered voice agent system for conducting 30-60 minute welcome feedback calls with IndiaMART customers. The system uses Google Speech-to-Text, Google Gemini LLM, and Google Text-to-Speech to create natural conversational experiences while tracking mandatory checklist items.

## Features

- **Real-time Voice Conversation**: Push-to-talk interface for natural voice interactions
- **Text Chat Option**: Alternative text-based communication for testing
- **Live Checklist Tracking**: Real-time visualization of conversation progress
- **Intelligent Context Management**: AI tracks which topics have been covered
- **Automated Report Generation**: Comprehensive call reports with quality metrics
- **Natural Human-like Responses**: Conversational AI powered by Gemini 2.0 Flash

## System Architecture

```
User Voice Input → Google STT → Gemini LLM → Google TTS → User Audio Output
                                    ↓
                            Checklist Manager
                                    ↓
                            Report Generator
```

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Google Cloud Account** with the following APIs enabled:
   - Cloud Speech-to-Text API
   - Cloud Text-to-Speech API
3. **Google Gemini API Key** (free tier available)
4. **Modern web browser** with microphone access

## Installation Steps

### 1. Clone or Navigate to Project Directory

```bash
cd C:\Users\Indiamart\Desktop\Code\indiamart-voice-agent
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Google Cloud Credentials

#### Option A: Using Google Cloud Console (Recommended)

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project or select existing one
3. Enable the following APIs:
   - Cloud Speech-to-Text API
   - Cloud Text-to-Speech API

4. Create a Service Account:
   - Navigate to "IAM & Admin" → "Service Accounts"
   - Click "Create Service Account"
   - Give it a name (e.g., "indiamart-voice-agent")
   - Grant roles: "Cloud Speech Administrator" and "Cloud Text-to-Speech User"
   - Click "Create Key" and download JSON file

5. Save the JSON file in your project directory

#### Option B: Using gcloud CLI

```bash
gcloud auth application-default login
```

### 4. Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the API key

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example file
copy .env.example .env
```

Edit `.env` and add your credentials:

```
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\Indiamart\Desktop\Code\indiamart-voice-agent\your-credentials.json
GEMINI_API_KEY=your_gemini_api_key_here
SECRET_KEY=your_random_secret_key_here
```

## Running the Application

### Start the Server

```bash
python app.py
```

You should see:
```
Starting IndiaMART Voice Agent Server...
Open http://localhost:5000 in your browser
```

### Access the Application

1. Open your web browser
2. Navigate to: `http://localhost:5000`
3. Allow microphone access when prompted

## How to Use

### Starting a Call

1. Click the **"📞 Start Call"** button
2. The AI agent will greet you with an opening message
3. Audio will play automatically

### Talking to the Agent

**Option 1: Voice Input (Push-to-Talk)**
1. Press and hold the **"🎤 Push to Talk"** button
2. Speak your message clearly
3. Release the button when done
4. The system will transcribe, process, and respond

**Option 2: Text Input**
1. Type your message in the text box
2. Click "Send" or press Enter
3. The AI will respond with both text and voice

### During the Call

- **Watch the Checklist**: The right panel shows real-time progress on mandatory topics
- **View Conversation**: All exchanges appear in the conversation panel
- **Listen to Responses**: Audio plays automatically from the AI agent

### Ending the Call

1. Click the **"❌ End Call"** button
2. A comprehensive report will be generated automatically
3. View the report modal with:
   - Checklist completion percentage
   - Topics covered and missed
   - Quality score
   - Recommendations
4. Download the report as JSON

## Mandatory Checklist Topics

The system tracks these 5 mandatory topics:

1. **Buylead Feedback & Correction** - Understanding lead quality and relevance
2. **Catalogue Discussion** - Reviewing product listings
3. **PNS (Preferred Number Service)** - Ensuring the service is working
4. **LMS (Lead Management System)** - Checking usage and gathering feedback
5. **Ratings and Catalog Review** - Discussing seller ratings

## Understanding the Checklist Tracker

- **Green Progress Bar**: Indicates sub-points completed within a topic
- **Checkmark (☑)**: Topic fully completed
- **Completion Percentage**: Overall progress across all topics
- **Real-time Updates**: Checklist updates as conversation progresses

## Report Metrics

After each call, the system generates a report with:

- **Checklist Completion**: Percentage of topics covered (0-100%)
- **Quality Score**: Overall call quality (0-5 scale)
- **Topics Covered**: List of successfully addressed topics
- **Topics Missed**: List of pending topics
- **Missed Checklist Items**: Specific sub-points not completed
- **Recommendations**: Suggestions for improvement

### Quality Score Calculation

- **4.5-5.0**: Excellent - All topics comprehensively covered
- **3.5-4.4**: Good - Most topics covered adequately
- **2.5-3.4**: Fair - Several topics need follow-up
- **Below 2.5**: Needs Improvement - Major topics missed

## Project Structure

```
indiamart-voice-agent/
├── app.py                      # Flask backend with WebSocket
├── config.py                   # Configuration settings
├── checklist_manager.py        # Checklist tracking logic
├── llm_handler.py             # Gemini LLM integration
├── stt_handler.py             # Google Speech-to-Text
├── tts_handler.py             # Google Text-to-Speech
├── report_generator.py         # Report generation
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create this)
├── .env.example               # Environment template
├── templates/
│   └── index.html             # Main UI template
├── static/
│   ├── css/
│   │   └── style.css          # Styling
│   └── js/
│       └── app.js             # Frontend logic
└── README.md                   # This file
```

## Troubleshooting

### Issue: "Could not access microphone"

**Solution**:
- Check browser permissions
- Allow microphone access when prompted
- Try using HTTPS (required by some browsers)

### Issue: "Google Cloud credentials not found"

**Solution**:
- Verify the path in `.env` file is correct
- Use absolute path for `GOOGLE_APPLICATION_CREDENTIALS`
- Ensure JSON file has proper permissions

### Issue: "Gemini API error"

**Solution**:
- Verify API key is correct in `.env`
- Check if you have API quota remaining
- Ensure you're using `gemini-2.0-flash-exp` model

### Issue: "Module not found" errors

**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: Audio not playing

**Solution**:
- Check browser audio settings
- Ensure speakers/headphones are connected
- Try refreshing the page

### Issue: Checklist not updating

**Solution**:
- The AI infers topics from conversation context
- Speak naturally about the topic areas
- Use keywords related to topics (e.g., "buylead", "catalogue", "PNS")

## Free Tier Limits

### Google Cloud Speech-to-Text
- **Free**: 60 minutes per month
- **After**: $0.006 per 15 seconds

### Google Cloud Text-to-Speech
- **Free**: 1 million characters per month (WaveNet voices)
- **After**: Standard pricing applies

### Google Gemini API
- **Free Tier**: 15 requests per minute, 1500 requests per day
- Model: gemini-2.0-flash-exp

## Tips for Best Results

1. **Speak Clearly**: Enunciate words for better transcription
2. **Use Push-to-Talk**: Press and hold while speaking, release when done
3. **Natural Conversation**: The AI responds better to natural language
4. **Cover All Topics**: Ensure you discuss each checklist item
5. **Good Audio Quality**: Use a good microphone in a quiet environment

## Demo Script for Testing

Here's a sample conversation to test all features:

```
Agent: "Hello! This is calling from IndiaMART..."

You: "Yes, I'm the business owner. I have some time to talk."

Agent: [Discusses buybleads]

You: "The leads I'm getting are not very relevant to my business."

Agent: [Addresses concerns and moves to catalogue]

You: "My catalogue has about 50 products listed."

Agent: [Discusses PNS]

You: "Yes, the preferred number is working fine."

Agent: [Discusses LMS]

You: "I haven't been using the lead management system much."

Agent: [Discusses ratings]

You: "My current rating is 4.2 stars."

[Continue until all topics are covered]

You: "That covers everything, thank you!"
```

## Security Notes

- Never commit `.env` file to version control
- Keep your Google Cloud credentials secure
- Rotate API keys regularly
- Use HTTPS in production
- Implement authentication for production use

## Future Enhancements

- [ ] Multi-language support (Hindi, regional languages)
- [ ] Voice Activity Detection (VAD) for hands-free operation
- [ ] Advanced analytics dashboard
- [ ] Call recording and playback
- [ ] Integration with IndiaMART CRM
- [ ] Sentiment analysis during calls
- [ ] Real-time supervisor monitoring

## Support

For issues or questions:
1. Check this README thoroughly
2. Review error messages in browser console (F12)
3. Check Python console for backend errors
4. Verify all credentials are correctly configured

## License

This project is developed for IndiaMART hackathon.

## Acknowledgments

- Google Cloud Speech-to-Text
- Google Cloud Text-to-Speech
- Google Gemini AI
- Flask and Flask-SocketIO
- Socket.IO

---

**Built with ❤️ for IndiaMART Hackathon**
