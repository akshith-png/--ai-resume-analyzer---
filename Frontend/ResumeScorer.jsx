import { useState } from 'react';
import axios from 'axios';

function ResumeScorer() {
  const [text, setText] = useState('');
  const [score, setScore] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    const payload = {
      body: JSON.stringify({
        text,
        resumeId: `resume-${Date.now()}`
      })
    };

    try {
      const res = await axios.post(
        'https://d4sog33je6.execute-api.us-east-1.amazonaws.com/prod/score',
        payload,
        { headers: { 'Content-Type': 'application/json' } }
      );
      const result = JSON.parse(res.data.body);
      setScore(result.score);
    } catch (err) {
      alert('Error scoring resume');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '2rem', maxWidth: '600px', margin: 'auto' }}>
      <h2>AI Resume Analyzer</h2>
      <textarea
        rows="6"
        style={{ width: '100%', padding: '1rem' }}
        placeholder="Paste your resume text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <button
        onClick={handleSubmit}
        disabled={loading}
        style={{ marginTop: '1rem', padding: '0.5rem 1rem' }}
      >
        {loading ? 'Scoring...' : 'Analyze'}
      </button>
      {score !== null && (
        <div style={{ marginTop: '1rem', fontWeight: 'bold' }}>
          Resume Score: {score}
        </div>
      )}
    </div>
  );
}

export default ResumeScorer;