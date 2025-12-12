from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import base64
import os
from config import Config
from checklist_manager import ChecklistManager
from llm_handler import LLMHandler
from stt_handler import STTHandler
from tts_handler import TTSHandler
from report_generator import ReportGenerator

app = Flask(__name__)
app.config['SECRET_KEY'] = Config.SECRET_KEY
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Global session storage (in production, use proper session management)
sessions = {}

def get_or_create_session(session_id):
    """Get or create a session for the user"""
    if session_id not in sessions:
        checklist_manager = ChecklistManager()
        sessions[session_id] = {
            'checklist_manager': checklist_manager,
            'llm_handler': LLMHandler(checklist_manager),
            'stt_handler': STTHandler(),
            'tts_handler': TTSHandler(),
            'report_generator': ReportGenerator(checklist_manager),
            'call_active': False
        }
    return sessions[session_id]

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print(f"Client connected: {request.sid}")
    emit('connected', {'session_id': request.sid})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print(f"Client disconnected: {request.sid}")

@socketio.on('start_call')
def handle_start_call():
    """Initialize and start the call"""
    session_id = request.sid
    session = get_or_create_session(session_id)

    if not session['call_active']:
        session['call_active'] = True

        # Generate opening message
        opening_message = session['llm_handler'].generate_opening_message()

        # Convert to speech
        audio_base64 = session['tts_handler'].synthesize_speech(opening_message)

        # Send response
        emit('agent_response', {
            'text': opening_message,
            'audio': audio_base64
        })

        # Send initial checklist
        checklist_status = session['checklist_manager'].get_checklist_status()
        emit('checklist_update', checklist_status)

        print("Call started successfully")
    else:
        emit('error', {'message': 'Call already active'})

@socketio.on('audio_data')
def handle_audio_data(data):
    """Process audio data from client"""
    session_id = request.sid
    session = get_or_create_session(session_id)

    try:
        # Decode audio data
        audio_bytes = base64.b64decode(data['audio'])

        # Transcribe audio
        transcript = session['stt_handler'].transcribe_audio(audio_bytes)

        if transcript:
            print(f"User said: {transcript}")

            # Send transcript to client
            emit('user_transcript', {'text': transcript})

            # Process with LLM
            ai_response = session['llm_handler'].process_message(transcript)

            # Convert to speech
            audio_base64 = session['tts_handler'].synthesize_speech(ai_response)

            # Send response
            emit('agent_response', {
                'text': ai_response,
                'audio': audio_base64
            })

            # Send updated checklist
            checklist_status = session['checklist_manager'].get_checklist_status()
            completion = session['checklist_manager'].get_completion_percentage()
            print(f"📤 Sending checklist update to UI - Completion: {completion}%")
            emit('checklist_update', checklist_status)

        else:
            emit('error', {'message': 'Could not transcribe audio'})

    except Exception as e:
        print(f"Error processing audio: {e}")
        emit('error', {'message': f'Error processing audio: {str(e)}'})

@socketio.on('text_message')
def handle_text_message(data):
    """Process text message from client (for testing without audio)"""
    session_id = request.sid
    session = get_or_create_session(session_id)

    try:
        user_message = data['text']
        print(f"User typed: {user_message}")

        # Send to client
        emit('user_transcript', {'text': user_message})

        # Process with LLM
        ai_response = session['llm_handler'].process_message(user_message)

        # Convert to speech
        audio_base64 = session['tts_handler'].synthesize_speech(ai_response)

        # Send response
        emit('agent_response', {
            'text': ai_response,
            'audio': audio_base64
        })

        # Send updated checklist
        checklist_status = session['checklist_manager'].get_checklist_status()
        completion = session['checklist_manager'].get_completion_percentage()
        print(f"📤 Sending checklist update to UI (text) - Completion: {completion}%")
        emit('checklist_update', checklist_status)

    except Exception as e:
        print(f"Error processing text: {e}")
        emit('error', {'message': f'Error processing text: {str(e)}'})

@socketio.on('end_call')
def handle_end_call():
    """End the call and generate report"""
    session_id = request.sid
    session = get_or_create_session(session_id)

    try:
        session['call_active'] = False

        # Generate report
        report = session['report_generator'].generate_report()
        html_report = session['report_generator'].generate_html_report(report)

        # Send report
        emit('call_ended', {
            'report': report,
            'html_report': html_report
        })

        print("Call ended, report generated")

    except Exception as e:
        print(f"Error ending call: {e}")
        emit('error', {'message': f'Error ending call: {str(e)}'})

@socketio.on('get_checklist')
def handle_get_checklist():
    """Get current checklist status"""
    session_id = request.sid
    session = get_or_create_session(session_id)

    checklist_status = session['checklist_manager'].get_checklist_status()
    emit('checklist_update', checklist_status)

if __name__ == '__main__':
    # Ensure template and static directories exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)

    print("Starting IndiaMART Voice Agent Server...")
    print("Open http://localhost:5000 in your browser")

    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
