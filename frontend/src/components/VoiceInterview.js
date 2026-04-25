import React, { useState } from 'react';
import { submitVoiceAnswer } from '../services/api';

export default function VoiceInterview() {
  const [isRecording, setIsRecording] = useState(false);
  const [feedback, setFeedback] = useState("");

  const start = () => {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
      alert("Speech recognition is not supported in this browser.");
      return;
    }

    const r = new SpeechRecognition();
    r.start();
    setIsRecording(true);

    r.onresult = async e => {
      const text = e.results[0][0].transcript;
      setIsRecording(false);
      const res = await submitVoiceAnswer(text);
      setFeedback(res.feedback);
    };

    r.onerror = () => {
      setIsRecording(false);
      alert("Error occurred in speech recognition.");
    };
  }

  return (
    <div className="glass-card">
      <h3>AI Voice Interview</h3>
      <p style={{ margin: '1rem 0' }}>Practice your interview skills with our AI coach. Click to start speaking.</p>
      <button 
        onClick={start} 
        style={{ background: isRecording ? '#ef4444' : '#6366f1' }}
      >
        {isRecording ? "Listening..." : "🎤 Start Interview"}
      </button>
      {feedback && (
        <div style={{ marginTop: '1.5rem', borderTop: '1px solid rgba(255,255,255,0.1)', paddingTop: '1rem' }}>
          <h4 style={{ color: '#10b981' }}>AI Feedback:</h4>
          <p className="ai-feedback">{feedback}</p>
        </div>
      )}
    </div>
  );
}
