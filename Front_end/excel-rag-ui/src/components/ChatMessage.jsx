
import { Sparkles, User, Copy, ThumbsUp, ThumbsDown } from "lucide-react";
import MarkdownRenderer from "./MarkdownRenderer";
import "./ChatMessage.css";

function ChatMessage({ message }) {
  const isAssistant = message.role === "assistant";

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(message.content);
    } catch (error) {
      console.error("Unable to copy message:", error);
    }
  };

  return (
    <div className={`message-row ${message.role}`}>

      <div className="message-avatar">
        {isAssistant ? (
          <Sparkles size={18} />
        ) : (
          <User size={18} />
        )}
      </div>

      <div className="message-content">

        <p className="message-author">
          {isAssistant ? "Product Assistant" : "You"}
        </p>

        <div className="message-text">
          {isAssistant ? (
            <MarkdownRenderer content={message.content} />
          ) : (
            message.content
          )}
        </div>

        {isAssistant && (
          <div className="message-actions">
            <button onClick={handleCopy} title="Copy response">
              <Copy size={15} />
            </button>

            <button title="Good response">
              <ThumbsUp size={15} />
            </button>

            <button title="Bad response">
              <ThumbsDown size={15} />
            </button>
          </div>
        )}

      </div>
    </div>
  );
}

export default ChatMessage;
