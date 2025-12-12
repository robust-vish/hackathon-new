// WebSocket connection
let socket;
let mediaRecorder;
let audioChunks = [];
let isCallActive = false;
let isRecording = false;
let audioStream = null;
let silenceDetectionTimer = null;
let isSpeaking = false;

// DOM elements
const startCallBtn = document.getElementById('startCallBtn');
const endCallBtn = document.getElementById('endCallBtn');
const recordBtn = document.getElementById('recordBtn');
const textInput = document.getElementById('textInput');
const sendTextBtn = document.getElementById('sendTextBtn');
const conversationArea = document.getElementById('conversationArea');
const recordingIndicator = document.getElementById('recordingIndicator');
const callStatus = document.getElementById('callStatus');
const audioPlayer = document.getElementById('audioPlayer');
const reportModal = document.getElementById('reportModal');
const reportContent = document.getElementById('reportContent');
const closeModal = document.querySelector('.close');

// Checklist elements mapping
const checklistMapping = {
    'buylead_feedback': 0,
    'catalogue_discussion': 1,
    'pns_service': 2,
    'lms_feedback': 3,
    'ratings_review': 4
};

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeWebSocket();
    setupEventListeners();
});

function initializeWebSocket() {
    socket = io();

    socket.on('connect', () => {
        console.log('Connected to server');
        updateStatus('Ready', 'idle');
    });

    socket.on('disconnect', () => {
        console.log('Disconnected from server');
        updateStatus('Disconnected', 'idle');
    });

    socket.on('agent_response', (data) => {
        addMessageToConversation('Agent', data.text);
        if (data.audio) {
            playAudio(data.audio);
        }
    });

    socket.on('user_transcript', (data) => {
        addMessageToConversation('You', data.text);
    });

    socket.on('checklist_update', (data) => {
        updateChecklist(data);
    });

    socket.on('call_ended', (data) => {
        showReport(data.report, data.html_report);
    });

    socket.on('error', (data) => {
        console.error('Error:', data.message);
        alert('Error: ' + data.message);
    });
}

function setupEventListeners() {
    startCallBtn.addEventListener('click', startCall);
    endCallBtn.addEventListener('click', endCall);

    // Text input
    sendTextBtn.addEventListener('click', sendTextMessage);
    textInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendTextMessage();
        }
    });

    // Modal
    closeModal.addEventListener('click', () => {
        reportModal.classList.remove('active');
    });

    window.addEventListener('click', (e) => {
        if (e.target === reportModal) {
            reportModal.classList.remove('active');
        }
    });
}

async function startCall() {
    socket.emit('start_call');
    isCallActive = true;

    // Update UI
    startCallBtn.disabled = true;
    endCallBtn.disabled = false;
    textInput.disabled = false;
    sendTextBtn.disabled = false;

    // Clear conversation
    conversationArea.innerHTML = '';

    updateStatus('Call Active', 'active');

    // Start continuous listening
    await startContinuousListening();
}

function endCall() {
    socket.emit('end_call');
    isCallActive = false;

    // Stop continuous listening
    stopContinuousListening();

    // Update UI
    startCallBtn.disabled = false;
    endCallBtn.disabled = true;
    textInput.disabled = true;
    sendTextBtn.disabled = true;

    updateStatus('Call Ended', 'idle');
}

async function startContinuousListening() {
    try {
        // Request microphone access
        audioStream = await navigator.mediaDevices.getUserMedia({
            audio: {
                echoCancellation: true,
                noiseSuppression: true,
                autoGainControl: true
            }
        });

        // Create audio context for volume detection
        const audioContext = new AudioContext();
        const analyser = audioContext.createAnalyser();
        const microphone = audioContext.createMediaStreamSource(audioStream);

        analyser.fftSize = 512;
        analyser.smoothingTimeConstant = 0.8;
        microphone.connect(analyser);

        const bufferLength = analyser.frequencyBinCount;
        const dataArray = new Uint8Array(bufferLength);

        // Voice Activity Detection - More sensitive settings
        const SILENCE_THRESHOLD = 25; // Lower = more sensitive (0-255)
        const SPEECH_THRESHOLD = 35;  // Lower = detects speech earlier
        const SILENCE_DURATION = 2000; // 2 seconds of silence to stop recording (longer to capture full sentences)

        let silenceStart = null;
        let speechStart = null;

        function detectVoice() {
            if (!isCallActive) return;

            analyser.getByteFrequencyData(dataArray);
            const average = dataArray.reduce((a, b) => a + b) / bufferLength;

            // User is speaking
            if (average > SPEECH_THRESHOLD) {
                if (!isSpeaking && !isRecording) {
                    // Start recording
                    isSpeaking = true;
                    speechStart = Date.now();
                    startRecordingChunk();
                }
                silenceStart = null;
            }
            // Silence detected
            else if (average < SILENCE_THRESHOLD && isSpeaking) {
                if (!silenceStart) {
                    silenceStart = Date.now();
                }

                // If silence for more than SILENCE_DURATION, stop recording
                if (Date.now() - silenceStart > SILENCE_DURATION) {
                    isSpeaking = false;
                    silenceStart = null;
                    if (isRecording) {
                        stopRecordingChunk();
                    }
                }
            }

            requestAnimationFrame(detectVoice);
        }

        detectVoice();

        console.log('Continuous listening started');
        updateStatus('Listening...', 'active');

    } catch (error) {
        console.error('Error starting continuous listening:', error);
        alert('Could not access microphone. Please check permissions and try using text input instead.');
    }
}

function stopContinuousListening() {
    if (audioStream) {
        audioStream.getTracks().forEach(track => track.stop());
        audioStream = null;
    }
    if (mediaRecorder && isRecording) {
        stopRecordingChunk();
    }
    isSpeaking = false;
}

async function startRecordingChunk() {
    if (!isCallActive || isRecording) return;

    try {
        audioChunks = [];

        // Use the existing audioStream
        mediaRecorder = new MediaRecorder(audioStream, {
            mimeType: 'audio/webm;codecs=opus'
        });

        mediaRecorder.ondataavailable = (event) => {
            if (event.data.size > 0) {
                audioChunks.push(event.data);
            }
        };

        mediaRecorder.onstop = async () => {
            const audioBlob = new Blob(audioChunks, { type: 'audio/webm' });

            // Only send if audio is significant (more than 500 bytes - lower threshold)
            if (audioBlob.size > 500) {
                console.log(`Sending audio chunk: ${audioBlob.size} bytes`);
                await sendAudioData(audioBlob);
            } else {
                console.log(`Audio too small, skipping: ${audioBlob.size} bytes`);
            }
        };

        mediaRecorder.start();
        isRecording = true;
        recordingIndicator.classList.add('active');
        updateStatus('You are speaking...', 'recording');

    } catch (error) {
        console.error('Error starting recording:', error);
    }
}

function stopRecordingChunk() {
    if (!isRecording || !mediaRecorder) return;

    mediaRecorder.stop();
    isRecording = false;
    recordingIndicator.classList.remove('active');
    updateStatus('Processing...', 'active');
}

async function sendAudioData(audioBlob) {
    try {
        const reader = new FileReader();
        reader.onloadend = () => {
            const base64Audio = reader.result.split(',')[1];
            socket.emit('audio_data', { audio: base64Audio });
        };
        reader.readAsDataURL(audioBlob);
    } catch (error) {
        console.error('Error sending audio:', error);
    }
}

function sendTextMessage() {
    const message = textInput.value.trim();
    if (!message || !isCallActive) return;

    socket.emit('text_message', { text: message });
    textInput.value = '';
}

function playAudio(base64Audio) {
    const audioBlob = base64ToBlob(base64Audio, 'audio/wav');
    const audioUrl = URL.createObjectURL(audioBlob);

    audioPlayer.src = audioUrl;
    audioPlayer.play();

    // Update status when audio finishes
    audioPlayer.onended = () => {
        if (isCallActive) {
            updateStatus('Listening...', 'active');
        }
    };
}

function base64ToBlob(base64, mimeType) {
    const byteCharacters = atob(base64);
    const byteNumbers = new Array(byteCharacters.length);

    for (let i = 0; i < byteCharacters.length; i++) {
        byteNumbers[i] = byteCharacters.charCodeAt(i);
    }

    const byteArray = new Uint8Array(byteNumbers);
    return new Blob([byteArray], { type: mimeType });
}

function addMessageToConversation(speaker, message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `conversation-message ${speaker === 'You' ? 'user' : 'agent'}`;

    messageDiv.innerHTML = `
        <div class="speaker">${speaker}</div>
        <div class="message-text">${message}</div>
    `;

    conversationArea.appendChild(messageDiv);
    conversationArea.scrollTop = conversationArea.scrollHeight;
}

function updateChecklist(checklistData) {
    console.log('📥 Received checklist update:', checklistData);

    const checklistItems = document.querySelectorAll('.checklist-item');
    let totalCompleted = 0;
    let totalItems = Object.keys(checklistData).length;

    Object.keys(checklistData).forEach((key) => {
        const item = checklistData[key];
        const index = checklistMapping[key];

        if (index !== undefined && checklistItems[index]) {
            const itemElement = checklistItems[index];
            const progressFill = itemElement.querySelector('.progress-fill');
            const checkbox = itemElement.querySelector('.checkbox');

            // Update progress bar
            progressFill.style.width = `${item.completion}%`;

            // Update completion status
            if (item.completed) {
                itemElement.classList.add('completed');
                checkbox.textContent = '☑';
                totalCompleted++;
            } else {
                itemElement.classList.remove('completed');
                checkbox.textContent = '☐';
            }
        }
    });

    // Update overall completion
    const completionPercentage = Math.round((totalCompleted / totalItems) * 100);
    console.log(`✅ UI Update: ${totalCompleted}/${totalItems} topics = ${completionPercentage}%`);
    document.getElementById('completionPercentage').textContent = `${completionPercentage}%`;
    document.getElementById('topicsCompleted').textContent = `${totalCompleted}/${totalItems}`;

    // Update completion badge color
    const completionBadge = document.querySelector('.completion-badge');
    if (completionPercentage === 100) {
        completionBadge.style.background = 'linear-gradient(135deg, #4CAF50 0%, #45a049 100%)';
    } else if (completionPercentage >= 60) {
        completionBadge.style.background = 'linear-gradient(135deg, #ff9800 0%, #f57c00 100%)';
    }
}

function updateStatus(text, state) {
    const statusText = callStatus.querySelector('span:last-child');
    const statusIndicator = callStatus.querySelector('.status-indicator');

    statusText.textContent = text;
    statusIndicator.className = `status-indicator ${state}`;
}

function showReport(report, htmlReport) {
    // Build report content
    let reportHTML = `
        <div class="report-section">
            <h3>Call Summary</h3>
            <div class="report-metric">
                <strong>Timestamp:</strong> ${report.timestamp}
            </div>
            <div class="report-metric">
                <strong>Duration:</strong> ${report.call_duration}
            </div>
            <div class="report-metric ${getScoreClass(report.checklist_completion)}">
                <strong>Checklist Completion:</strong> ${report.checklist_completion}
            </div>
            <div class="report-metric ${getScoreClass(report.overall_quality_score)}">
                <strong>Quality Score:</strong> ${report.overall_quality_score}
            </div>
        </div>

        <div class="report-section">
            <h3>Topics Covered</h3>
            ${report.topics_covered.length > 0
                ? '<ul>' + report.topics_covered.map(t => `<li>✅ ${t}</li>`).join('') + '</ul>'
                : '<p>No topics covered</p>'}
        </div>

        <div class="report-section">
            <h3>Topics Missed</h3>
            ${report.topics_missed.length > 0
                ? '<ul>' + report.topics_missed.map(t => `<li>❌ ${t}</li>`).join('') + '</ul>'
                : '<p>✅ All topics covered!</p>'}
        </div>

        <div class="report-section">
            <h3>Missed Checklist Items</h3>
            ${report.missed_checklist_items.length > 0
                ? '<ul>' + report.missed_checklist_items.map(i => `<li>⚠️ ${i}</li>`).join('') + '</ul>'
                : '<p>✅ All checklist items completed!</p>'}
        </div>

        <div class="report-section">
            <h3>Recommendations</h3>
            <ul>
                ${report.recommendations.map(r => `<li>💡 ${r}</li>`).join('')}
            </ul>
        </div>
    `;

    reportContent.innerHTML = reportHTML;
    reportModal.classList.add('active');

    // Store report for download
    window.currentReport = report;
}

function getScoreClass(scoreString) {
    const value = parseFloat(scoreString);
    if (scoreString.includes('%')) {
        return value >= 80 ? 'success' : value >= 60 ? 'warning' : 'error';
    } else if (scoreString.includes('/')) {
        const score = parseFloat(scoreString.split('/')[0]);
        return score >= 4 ? 'success' : score >= 3 ? 'warning' : 'error';
    }
    return '';
}

// Download report functionality
document.getElementById('downloadReportBtn').addEventListener('click', () => {
    if (window.currentReport) {
        const dataStr = JSON.stringify(window.currentReport, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `call_report_${Date.now()}.json`;
        link.click();
        URL.revokeObjectURL(url);
    }
});
