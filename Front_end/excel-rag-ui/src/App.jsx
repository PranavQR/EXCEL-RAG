
import { useState } from "react";
import { Sun, Moon, Sparkles } from "lucide-react";

import ChatWindow from "./components/ChatWindow";
import MessageInput from "./components/MessageInput";
import { sendChatMessage } from "./services/api";

import "./App.css";

function App() {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [darkMode, setDarkMode] = useState(true);

  const handleSendMessage = async (question) => {
    if (!question.trim() || loading) return;

    const userMessage = {
      id: Date.now(),
      role: "user",
      content: question,
    };

    setMessages((previous) => [...previous, userMessage]);
    setLoading(true);
    setError("");

    try {
      const response = await sendChatMessage(question);

      const assistantMessage = {
        id: Date.now() + 1,
        role: "assistant",
        content: response.answer,
      };

      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleNewChat = () => {
    if (loading) return;

    setMessages([]);
    setError("");
  };

  return (
    <div className={`app-layout ${darkMode ? "dark-theme" : "light-theme"}`}>

      <header className="top-header">
        <div className="app-brand">
          <div className="app-brand-icon">
            <Sparkles size={19} />
          </div>

          <div>
            <h2>Excel Product Intelligence</h2>
            <p>RAG-powered product research</p>
          </div>
        </div>

        <div className="header-actions">
          <button
            className="new-conversation-button"
            onClick={handleNewChat}
            disabled={loading}
          >
            + New conversation
          </button>

          <button
            className="theme-toggle"
            onClick={() => setDarkMode((previous) => !previous)}
            title={darkMode ? "Switch to light mode" : "Switch to dark mode"}
            aria-label="Toggle color theme"
          >
            {darkMode ? <Sun size={18} /> : <Moon size={18} />}
          </button>
        </div>
      </header>

      <ChatWindow
        messages={messages}
        onSuggestionClick={handleSendMessage}
      />

      {loading && (
        <div className="loading-message">
          <span className="loading-dot"></span>
          Analyzing your product data...
        </div>
      )}

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      <MessageInput
        onSend={handleSendMessage}
        disabled={loading}
      />

    </div>
  );
}

export default App;
