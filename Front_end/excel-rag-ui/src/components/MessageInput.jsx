
import { useState } from "react";
import { Send, Sparkles } from "lucide-react";
import "./MessageInput.css";

function MessageInput({ onSend, disabled = false }) {
  const [question, setQuestion] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();

    const trimmedQuestion = question.trim();

    if (!trimmedQuestion || disabled) return;

    onSend(trimmedQuestion);
    setQuestion("");
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  return (
    <div className="message-input-wrapper">

      <form className="message-input-container" onSubmit={handleSubmit}>

        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Ask anything about Amazon products..."
          rows={1}
          disabled={disabled}
        />

        <button
          type="submit"
          className="send-button"
          disabled={!question.trim() || disabled}
          aria-label="Send message"
        >
          <Send size={19} />
        </button>

      </form>

      <p className="input-footer">
        <Sparkles size={13} />
        Powered by your Excel RAG Intelligence Engine
      </p>

    </div>
  );
}

export default MessageInput;
