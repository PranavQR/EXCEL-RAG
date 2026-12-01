
import {
  Plus,
  MessageSquare,
  Search,
  Settings,
  ShoppingBag,
  PanelLeftClose,
  ChevronRight,
} from "lucide-react";

import "./Sidebar.css";

function Sidebar({ onNewChat }) {
  const recentChats = [
    "Best wireless headphones",
    "Amazon laptop recommendations",
    "Top rated kitchen products",
    "Budget smartphones under $500",
  ];

  return (
    <aside className="sidebar">

      {/* Logo */}
      <div className="sidebar-header">
        <div className="brand-logo">
          <ShoppingBag size={23} />
        </div>

        <div className="brand-info">
          <h2>Excel<span>RAG</span></h2>
          <p>Product Intelligence</p>
        </div>

        <button className="icon-button" title="Sidebar">
          <PanelLeftClose size={19} />
        </button>
      </div>

      {/* New Chat */}
      <div className="sidebar-actions">
        <button
          className="new-chat-button"
          onClick={onNewChat}
        >
          <Plus size={19} />
          <span>New Chat</span>
        </button>

        <button className="sidebar-search">
          <Search size={18} />
          <span>Search conversations</span>
          <span className="search-shortcut">⌘ K</span>
        </button>
      </div>

      {/* Recent Conversations */}
      <div className="recent-section">
        <p className="section-label">RECENT CONVERSATIONS</p>

        <div className="recent-chat-list">
          {recentChats.map((chat, index) => (
            <button className="recent-chat" key={index}>
              <MessageSquare size={17} />
              <span>{chat}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Bottom Section */}
      <div className="sidebar-bottom">
        <button className="settings-button">
          <Settings size={19} />
          <span>Settings</span>
          <ChevronRight size={16} />
        </button>

        <div className="sidebar-footer">
          <div className="user-avatar">U</div>

          <div className="user-info">
            <h4>My Workspace</h4>
            <p>Product Assistant</p>
          </div>
        </div>
      </div>

    </aside>
  );
}

export default Sidebar;
