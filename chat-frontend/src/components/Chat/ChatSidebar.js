import React, { useState } from 'react';
import Avatar from './Avatar';
import './ChatSidebar.css';

const ChatSidebar = ({ chats, activeChat, onSelectChat, onCreateChat, user, onLogout, onToggleTheme, theme }) => {
  const [searchQuery, setSearchQuery] = useState('');

  const filteredChats = chats.filter(chat =>
    chat.name.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const formatTime = (timestamp) => {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    const now = new Date();
    const isToday = date.toDateString() === now.toDateString();
    if (isToday) {
      return date.toLocaleTimeString('ru-RU', { hour: '2-digit', minute: '2-digit' });
    }
    return date.toLocaleDateString('ru-RU', { day: '2-digit', month: '2-digit' });
  };

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <div className="sidebar-user">
          <Avatar name={user?.username} size={40} />
          <span style={{ color: 'var(--text-light)', fontWeight: 500, fontSize: '15px' }}>
            {user?.username}
          </span>
        </div>
        <div className="sidebar-header-actions">
          <button className="icon-button" onClick={onToggleTheme} title="Сменить тему">
            {theme === 'light' ? '🌙' : '☀️'}
          </button>
          <button className="icon-button" onClick={onLogout} title="Выйти">
            ⏻
          </button>
        </div>
      </div>

      <div className="sidebar-search">
        <div className="search-input-wrapper">
          <span className="search-icon">🔍</span>
          <input
            type="text"
            className="search-input"
            placeholder="Поиск чатов..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </div>
      </div>

      <div className="sidebar-container">
        <div className="chat-list">
          {filteredChats.length === 0 ? (
            <div className="empty-chats">
              <div className="empty-chats-icon">💬</div>
              <p>{searchQuery ? 'Чаты не найдены' : 'Нет чатов. Создайте первый!'}</p>
            </div>
          ) : (
            filteredChats.map(chat => (
              <div
                key={chat.id}
                className={`chat-item ${activeChat?.id === chat.id ? 'active' : ''}`}
                onClick={() => onSelectChat(chat)}
              >
                <Avatar name={chat.name} size={48} />
                <div className="chat-item-info">
                  <div className="chat-item-name">{chat.name}</div>
                  <div className="chat-item-preview">
                    {chat.lastMessage || (chat.type === 'GROUP' ? 'Групповой чат' : 'Личный чат')}
                  </div>
                </div>
                <div className="chat-item-meta">
                  <span className="chat-item-time">{formatTime(chat.createdAt)}</span>
                  {chat.unread > 0 && (
                    <span className="chat-item-badge">{chat.unread}</span>
                  )}
                </div>
              </div>
            ))
          )}
        </div>

        <button className="new-chat-button" onClick={onCreateChat} title="Создать чат">
          +
        </button>
      </div>
    </div>
  );
};

export default ChatSidebar;
