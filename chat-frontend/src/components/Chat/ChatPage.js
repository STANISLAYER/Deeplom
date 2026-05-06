import React, { useState, useEffect, useCallback } from 'react';
import ChatSidebar from './ChatSidebar';
import ChatWindow from './ChatWindow';
import CreateChatModal from './CreateChatModal';
import { getUserChats } from '../../services/api';
import { connect, disconnect, isConnected } from '../../services/websocket';
import './ChatPage.css';

const ChatPage = ({ user, onLogout }) => {
  const [chats, setChats] = useState([]);
  const [activeChat, setActiveChat] = useState(null);
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [connectionStatus, setConnectionStatus] = useState('connecting');
  const [theme, setTheme] = useState(localStorage.getItem('theme') || 'light');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prev => prev === 'light' ? 'dark' : 'light');
  };

  const loadChats = useCallback(async () => {
    try {
      const res = await getUserChats();
      setChats(res.data);
    } catch (err) {
      console.error('Failed to load chats:', err);
    }
  }, []);

  useEffect(() => {
    loadChats();

    // Connect WebSocket
    setConnectionStatus('connecting');
    connect(
      () => {
        setConnectionStatus('connected');
        setTimeout(() => setConnectionStatus(''), 3000);
      },
      () => {
        setConnectionStatus('error');
      }
    );

    // Refresh chats periodically
    const interval = setInterval(loadChats, 10000);

    return () => {
      disconnect();
      clearInterval(interval);
    };
  }, [loadChats]);

  const handleSelectChat = (chat) => {
    setActiveChat(chat);
  };

  const handleChatCreated = (newChat) => {
    setChats(prev => [newChat, ...prev]);
    setActiveChat(newChat);
  };

  const handleChatDeleted = (chatId) => {
    setChats(prev => prev.filter(c => c.id !== chatId));
    if (activeChat?.id === chatId) {
      setActiveChat(null);
    }
  };

  const handleAvatarUpdated = (chatId, avatarUrl) => {
    setChats(prev => prev.map(c => c.id === chatId ? { ...c, avatarUrl } : c));
    if (activeChat?.id === chatId) {
      setActiveChat(prev => ({ ...prev, avatarUrl }));
    }
  };

  const handleLogout = () => {
    disconnect();
    sessionStorage.clear();
    onLogout();
  };

  return (
    <div className="chat-page">
      {connectionStatus && (
        <div className={`connection-status ${connectionStatus}`}>
          {connectionStatus === 'connecting' && '⏳ Подключение к серверу...'}
          {connectionStatus === 'connected' && '✓ Подключено'}
          {connectionStatus === 'error' && '⚠ Ошибка подключения. Переподключение...'}
        </div>
      )}

      <ChatSidebar
        chats={chats}
        activeChat={activeChat}
        onSelectChat={handleSelectChat}
        onCreateChat={() => setShowCreateModal(true)}
        user={user}
        onLogout={handleLogout}
        onToggleTheme={toggleTheme}
        theme={theme}
        onChatDeleted={handleChatDeleted}
      />

      <ChatWindow
        chat={activeChat}
        user={user}
        onAvatarUpdated={handleAvatarUpdated}
      />

      {showCreateModal && (
        <CreateChatModal
          onClose={() => setShowCreateModal(false)}
          onChatCreated={handleChatCreated}
          user={user}
        />
      )}
    </div>
  );
};

export default ChatPage;
