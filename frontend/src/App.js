import React, { useState } from "react";
import { analyze } from "./services/api";
import ATSChart from "./components/ATSChart";
import VoiceInterview from "./components/VoiceInterview";

export default function App() {
  const [file, setFile] = useState(null);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async () => {
    if (!file) {
      alert("Please upload a resume first.");
      return;
    }
    setLoading(true);
    try {
      const result = await analyze(file);
      setData(result);
    } catch (error) {
      console.error(error);
      alert("Failed to analyze resume. Make sure the backend is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>AI Career Copilot</h1>
      
      <div className="glass-card">
        <h3>Resume Intelligence</h3>
        <p style={{ margin: '1rem 0', color: '#94a3b8' }}>Upload your resume to get deep insights, ATS scoring, and job matching.</p>
        <input 
          type="file" 
          onChange={(e) => setFile(e.target.files[0])} 
          accept=".pdf,.docx,.txt"
        />
        <button onClick={handleAnalyze} disabled={loading}>
          {loading ? "Analyzing..." : "🚀 Analyze Resume"}
        </button>
      </div>

      {data && (
        <div className="result-grid">
          <div className="glass-card">
            <h3>Identified Skills</h3>
            <div style={{ marginTop: '1rem' }}>
              {data.skills.map((skill, i) => (
                <span key={i} className="skill-tag">{skill}</span>
              ))}
            </div>
          </div>

          <div className="glass-card">
            <h3>ATS Compatibility</h3>
            <div className="ats-score">{data.ats_score}%</div>
            <p style={{ textAlign: 'center', color: '#94a3b8' }}>Resume Relevance Score</p>
          </div>

          <ATSChart score={data.ats_score} />

          <VoiceInterview />

          <div className="glass-card" style={{ gridColumn: '1 / -1' }}>
            <h3>Recommended Opportunities</h3>
            <ul style={{ marginTop: '1rem', listStyle: 'none' }}>
              {data.jobs.map((job, i) => (
                <li key={i} style={{ 
                  padding: '1rem', 
                  borderBottom: '1px solid rgba(255,255,255,0.1)',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center'
                }}>
                  <span>{job}</span>
                  <span className="skill-tag" style={{ color: '#10b981', borderColor: '#10b981' }}>High Match</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="glass-card" style={{ gridColumn: '1 / -1' }}>
            <h3>AI Copilot Strategy</h3>
            <p className="ai-feedback" style={{ marginTop: '1rem' }}>{data.ai}</p>
          </div>
        </div>
      )}
    </div>
  );
}
