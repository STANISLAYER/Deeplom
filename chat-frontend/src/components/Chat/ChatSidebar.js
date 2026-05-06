import React, { useState, useEffect, useRef } from 'react';
import Avatar from './Avatar';
import { deleteChat } from '../../services/api';
import './ChatSidebar.css';

const ChatSidebar = ({ chats, activeChat, onSelectChat, onCreateChat, user, onLogout, onToggleTheme, theme, onChatDeleted }) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [contextMenu, setContextMenu] = useState(null);
  const [pinnedChats, setPinnedChats] = useState(() => {
    const saved = localStorage.getItem('pinnedChats');
    return saved ? JSON.parse(saved) : [];
  });
  const contextMenuRef = useRef(null);

  useEffect(() => {
    localStorage.setItem('pinnedChats', JSON.stringify(pinnedChats));
  }, [pinnedChats]);

  useEffect(() => {
    const handleClick = () => setContextMenu(null);
    document.addEventListener('click', handleClick);
    return () => document.removeEventListener('click', handleClick);
  }, []);

  const handleContextMenu = (e, chat) => {
    e.preventDefault();
    setContextMenu({
      x: e.clientX,
      y: e.clientY,
      chat: chat
    });
  };

  const handlePin = (chatId) => {
    setPinnedChats(prev => {
      if (prev.includes(chatId)) {
        return prev.filter(id => id !== chatId);
      }
      return [...prev, chatId];
    });
    setContextMenu(null);
  };

  const handleDelete = async (chat) => {
    if (!window.confirm(`Удалить чат "${chat.name}"? Это действие нельзя отменить.`)) {
      setContextMenu(null);
      return;
    }
    try {
      await deleteChat(chat.id);
      if (onChatDeleted) onChatDeleted(chat.id);
    } catch (err) {
      if (err.response?.status === 500) {
        alert('Только создатель может удалить чат');
      } else {
        alert('Ошибка удаления чата');
      }
    }
    setContextMenu(null);
  };

  const filteredChats = chats.filter(chat =>
    chat.name.toLowerCase().includes(searchQuery.toLowerCase())
  );

  // Sort: pinned first, then by creation date
  const sortedChats = [...filteredChats].sort((a, b) => {
    const aPinned = pinnedChats.includes(a.id);
    const bPinned = pinnedChats.includes(b.id);
    if (aPinned && !bPinned) return -1;
    if (!aPinned && bPinned) return 1;
    return 0;
  });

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
          {sortedChats.length === 0 ? (
            <div className="empty-chats">
              <div className="empty-chats-icon">💬</div>
              <p>{searchQuery ? 'Чаты не найдены' : 'Нет чатов. Создайте первый!'}</p>
            </div>
          ) : (
            sortedChats.map(chat => (
              <div
                key={chat.id}
                className={`chat-item ${activeChat?.id === chat.id ? 'active' : ''}`}
                onClick={() => onSelectChat(chat)}
                onContextMenu={(e) => handleContextMenu(e, chat)}
              >
                <Avatar name={chat.name} size={48} imageUrl={chat.avatarUrl} />
                <div className="chat-item-info">
                  <div className="chat-item-name">
                    {pinnedChats.includes(chat.id) && <span className="pin-icon">📌 </span>}
                    {chat.name}
                  </div>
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

      {contextMenu && (
        <div
          className="context-menu"
          ref={contextMenuRef}
          style={{ top: contextMenu.y, left: contextMenu.x }}
          onClick={(e) => e.stopPropagation()}
        >
          <div className="context-menu-item" onClick={() => handlePin(contextMenu.chat.id)}>
            <span className="context-menu-icon">
              {pinnedChats.includes(contextMenu.chat.id) ? '📌' : '📌'}
            </span>
            {pinnedChats.includes(contextMenu.chat.id) ? 'Открепить' : 'Закрепить'}
          </div>
          <div className="context-menu-divider" />
          <div className="context-menu-item context-menu-item-danger" onClick={() => handleDelete(contextMenu.chat)}>
            <span className="context-menu-icon">🗑️</span>
            Удалить чат
          </div>
        </div>
      )}
    </div>
  );
};

export default ChatSidebar;
