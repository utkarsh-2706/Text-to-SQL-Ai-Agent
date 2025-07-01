import React, { useState } from 'react';
import api from './api';
import './App.css';

function App() {
  const [input, setInput] = useState('');
  const [chat, setChat] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    if (!input.trim()) return;
    const userMessage = { role: 'user', content: input };
    setChat([...chat, userMessage]);
    setLoading(true);

    try {
      const res = await api.post('/ask', { question: input });
      const botMessage = {
        role: 'bot',
        content: `**SQL:** ${res.data.sql}\n\n**Result:** ${JSON.stringify(res.data.result.rows, null, 2)}`
      };
      setChat((prev) => [...prev, botMessage]);
    } catch (err) {
      setChat((prev) => [...prev, { role: 'bot', content: '❌ Error fetching response' }]);
    }

    setInput('');
    setLoading(false);
  };

  return (
    <div className="app">
      <h1>💬 SQL AI Chatbot</h1>
      <div className="chat-window">
        {chat.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            {msg.role === 'user' ? '🧑‍💻' : '🤖'}&nbsp;
            <span dangerouslySetInnerHTML={{ __html: msg.content.replace(/\n/g, '<br>') }} />
          </div>
        ))}
        {loading && <div className="message bot">🤖 Typing...</div>}
      </div>

      <div className="input-row">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a SQL question..."
        />
        <button onClick={handleAsk}>Ask</button>
      </div>
    </div>
  );
}

export default App;
