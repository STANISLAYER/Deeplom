import React, { useState, useEffect, useRef } from 'react';
import Avatar from './Avatar';
import { getChatHistory } from '../../services/api';
import { subscribeToChat, unsubscribeFromChat, sendMessage as wsSendMessage } from '../../services/websocket';
import './ChatWindow.css';

const ChatWindow = ({ chat, user }) => {
  const [messages, setMessages] = useState([]);
  const [inputText, setInputText] = useState('');
  const [showScrollButton, setShowScrollButton] = useState(false);
  const messagesEndRef = useRef(null);
  const messagesContainerRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    if (!chat) return;

    setMessages([]);

    // Load history
    getChatHistory(chat.id, 0, 100)
      .then(res => {
        const msgs = (res.data.content || []).reverse();
        setMessages(msgs);
        scrollToBottom();
      })
      .catch(err => console.error('Failed to load messages:', err));

    // Subscribe to WebSocket
    subscribeToChat(chat.id, (message) => {
      setMessages(prev => [...prev, message]);
      scrollToBottom();
    });

    return () => {
      unsubscribeFromChat(chat.id);
    };
  }, [chat]);

  const scrollToBottom = () => {
    setTimeout(() => {
      messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, 100);
  };

  const handleScroll = () => {
    if (!messagesContainerRef.current) return;
    const { scrollTop, scrollHeight, clientHeight } = messagesContainerRef.current;
    setShowScrollButton(scrollHeight - scrollTop - clientHeight > 200);
  };

  const handleSend = () => {
    if (!inputText.trim() || !chat) return;

    const message = {
      chatRoomId: chat.id,
      senderId: parseInt(user.userId),
      senderUsername: user.username,
      content: inputText.trim(),
      timestamp: new Date().toISOString(),
    };

    wsSendMessage(chat.id, message);
    setInputText('');
    inputRef.current?.focus();
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const formatTime = (timestamp) => {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    return date.toLocaleTimeString('ru-RU', { hour: '2-digit', minute: '2-digit' });
  };

  const formatDate = (timestamp) => {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    const today = new Date();
    const yesterday = new Date(today);
    yesterday.setDate(yesterday.getDate() - 1);

    if (date.toDateString() === today.toDateString()) return 'Сегодня';
    if (date.toDateString() === yesterday.toDateString()) return 'Вчера';
    return date.toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' });
  };

  const shouldShowDate = (msg, index) => {
    if (index === 0) return true;
    const prevDate = new Date(messages[index - 1].timestamp).toDateString();
    const currDate = new Date(msg.timestamp).toDateString();
    return prevDate !== currDate;
  };

  if (!chat) {
    return (
      <div className="chat-empty">
        <div className="chat-empty-icon">💬</div>
        <h2>ChatApp</h2>
        <p>Выберите чат из списка слева или создайте новый, чтобы начать общение</p>
      </div>
    );
  }

  const participantCount = chat.participantIds?.length || 0;

  return (
    <div className="chat-window">
      <div className="chat-window-header">
        <Avatar name={chat.name} size={42} />
        <div className="chat-window-header-info">
          <div className="chat-window-header-name">{chat.name}</div>
          <div className="chat-window-header-status">
            {chat.type === 'GROUP'
              ? `${participantCount} участник(ов)`
              : 'Личный чат'}
          </div>
        </div>
      </div>

      <div
        className="messages-container"
        ref={messagesContainerRef}
        onScroll={handleScroll}
      >
        {messages.map((msg, index) => {
          const isOwn = String(msg.senderId) === String(user.userId);
          return (
            <React.Fragment key={msg.id || index}>
              {shouldShowDate(msg, index) && (
                <div className="message-date-divider">
                  {formatDate(msg.timestamp)}
                </div>
              )}
              <div className={`message ${isOwn ? 'message-own' : 'message-other'}`}>
                {!isOwn && chat.type === 'GROUP' && (
                  <div className="message-sender">{msg.senderUsername}</div>
                )}
                <div className="message-text">{msg.content}</div>
                <div className="message-footer">
                  <span className="message-time">{formatTime(msg.timestamp)}</span>
                  {isOwn && <span className="message-status">✓✓</span>}
                </div>
              </div>
            </React.Fragment>
          );
        })}
        <div ref={messagesEndRef} />
      </div>

      {showScrollButton && (
        <button className="scroll-bottom-button" onClick={scrollToBottom}>
          ↓
        </button>
      )}

      <div className="message-input-container">
        <div className="message-input-wrapper">
          <textarea
            ref={inputRef}
            className="message-input"
            placeholder="Введите сообщение..."
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            onKeyDown={handleKeyDown}
            rows={1}
          />
        </div>
        <button
          className="send-button"
          onClick={handleSend}
          disabled={!inputText.trim()}
          title="Отправить"
        >
          ➤
        </button>
      </div>
    </div>
  );
};

export default ChatWindow;
