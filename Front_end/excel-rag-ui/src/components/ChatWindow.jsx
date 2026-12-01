
import { Sparkles, ShoppingCart, TrendingUp, Star } from "lucide-react";
import "./ChatWindow.css";
import MarkdownRenderer from "./MarkdownRenderer";
import ChatMessage from "./ChatMessage";

const suggestions = [
  {
    icon: ShoppingCart,
    title: "Find best-selling products",
    description: "Discover popular products in the dataset.",
    question: "Show me the best-selling products",
  },
  {
    icon: Star,
    title: "Top-rated products",
    description: "Explore products with the highest ratings.",
    question: "Show me the highest-rated products",
  },
  {
    icon: TrendingUp,
    title: "Compare products",
    description: "Compare prices, ratings and product details.",
    question: "Compare the best products by price and rating",
  },
];

function ChatWindow({ messages, onSuggestionClick }) {
  const hasMessages = messages.length > 0;

  return (
    <main className="chat-window">

      {!hasMessages ? (
        <div className="welcome-container">

          <div className="welcome-icon">
            <Sparkles size={27} />
          </div>

          <h1>
            Your Amazon Product
            <span> Intelligence Assistant</span>
          </h1>

          <p className="welcome-description">
            Ask questions about your product dataset.
            Discover insights, compare products and find
            exactly what you're looking for.
          </p>

          <div className="suggestion-grid">
            {suggestions.map((item, index) => {
              const Icon = item.icon;

              return (
                <button
                  className="suggestion-card"
                  key={index}
                  onClick={() => onSuggestionClick(item.question)}
                >
                  <div className="suggestion-icon">
                    <Icon size={20} />
                  </div>

                  <h3>{item.title}</h3>
                  <p>{item.description}</p>
                </button>
              );
            })}
          </div>

        </div>
      ) : (
        <div className="messages-container">
          {messages.map((message) => (
            <ChatMessage key={message.id} message={message} />
          ))}
        </div>
      )}

    </main>
  );
}

export default ChatWindow;
