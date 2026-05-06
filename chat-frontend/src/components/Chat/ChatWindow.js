import React, { useState, useEffect, useRef } from 'react';
import Avatar from './Avatar';
import ChatInfo from './ChatInfo';
import { getChatHistory, uploadFile, getFileUrl } from '../../services/api';
import { subscribeToChat, unsubscribeFromChat, sendMessage as wsSendMessage } from '../../services/websocket';
import './ChatWindow.css';

const ChatWindow = ({ chat, user, onAvatarUpdated }) => {
  const [messages, setMessages] = useState([]);
  const [showInfo, setShowInfo] = useState(false);
  const [inputText, setInputText] = useState('');
  const [showScrollButton, setShowScrollButton] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [recordingTime, setRecordingTime] = useState(0);
  const [uploading, setUploading] = useState(false);
  const longPressTimerRef = useRef(null);
  const messagesEndRef = useRef(null);
  const messagesContainerRef = useRef(null);
  const inputRef = useRef(null);
  const fileInputRef = useRef(null);
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);
  const recordingIntervalRef = useRef(null);

  useEffect(() => {
    if (!chat) return;

    setMessages([]);
    setShowInfo(false);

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
      messageType: 'TEXT',
      timestamp: new Date().toISOString(),
    };

    wsSendMessage(chat.id, message);
    setInputText('');
    inputRef.current?.focus();
  };

  const handleFileSelect = async (e) => {
    const file = e.target.files[0];
    if (!file || !chat) return;

    // Determine message type
    let messageType = 'IMAGE';
    if (file.type.startsWith('video/')) {
      messageType = 'VIDEO';
    } else if (file.type.startsWith('image/')) {
      messageType = 'IMAGE';
    }

    setUploading(true);
    try {
      const res = await uploadFile(file);
      const fileUrl = res.data.url;

      const message = {
        chatRoomId: chat.id,
        senderId: parseInt(user.userId),
        senderUsername: user.username,
        content: file.name,
        messageType: messageType,
        fileUrl: fileUrl,
        timestamp: new Date().toISOString(),
      };

      wsSendMessage(chat.id, message);
    } catch (err) {
      console.error('Failed to upload file:', err);
      alert('Ошибка загрузки файла');
    } finally {
      setUploading(false);
      e.target.value = '';
    }
  };

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;
      audioChunksRef.current = [];

      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data);
      };

      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
        const audioFile = new File([audioBlob], `voice_${Date.now()}.webm`, { type: 'audio/webm' });

        stream.getTracks().forEach(track => track.stop());

        setUploading(true);
        try {
          const res = await uploadFile(audioFile);
          const fileUrl = res.data.url;

          const message = {
            chatRoomId: chat.id,
            senderId: parseInt(user.userId),
            senderUsername: user.username,
            content: 'Голосовое сообщение',
            messageType: 'VOICE',
            fileUrl: fileUrl,
            timestamp: new Date().toISOString(),
          };

          wsSendMessage(chat.id, message);
        } catch (err) {
          console.error('Failed to upload voice:', err);
          alert('Ошибка отправки голосового сообщения');
        } finally {
          setUploading(false);
        }
      };

      mediaRecorder.start();
      setIsRecording(true);
      setRecordingTime(0);
      recordingIntervalRef.current = setInterval(() => {
        setRecordingTime(prev => prev + 1);
      }, 1000);
    } catch (err) {
      console.error('Microphone access denied:', err);
      alert('Нет доступа к микрофону');
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
      clearInterval(recordingIntervalRef.current);
      setRecordingTime(0);
    }
  };

  const cancelRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.ondataavailable = null;
      mediaRecorderRef.current.onstop = () => {
        mediaRecorderRef.current.stream.getTracks().forEach(track => track.stop());
      };
      mediaRecorderRef.current.stop();
      setIsRecording(false);
      clearInterval(recordingIntervalRef.current);
      setRecordingTime(0);
    }
  };

  const formatRecordingTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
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

  const renderMessageContent = (msg) => {
    const type = msg.messageType || 'TEXT';
    const fileUrl = msg.fileUrl ? `http://localhost:8083${msg.fileUrl}` : null;

    switch (type) {
      case 'IMAGE':
        return (
          <div className="message-media">
            <img
              src={fileUrl}
              alt={msg.content}
              className="message-image"
              onClick={() => window.open(fileUrl, '_blank')}
            />
          </div>
        );
      case 'VIDEO':
        return (
          <div className="message-media">
            <video controls className="message-video">
              <source src={fileUrl} />
            </video>
          </div>
        );
      case 'VOICE':
        return (
          <div className="message-voice">
            <span className="voice-icon">🎤</span>
            <audio controls className="message-audio">
              <source src={fileUrl} />
            </audio>
          </div>
        );
      default:
        return <div className="message-text">{msg.content}</div>;
    }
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
      <div className="chat-window-header" onClick={() => setShowInfo(true)} style={{ cursor: 'pointer' }}>
        <Avatar name={chat.name} size={42} imageUrl={chat.avatarUrl} />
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
                {renderMessageContent(msg)}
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
        {isRecording ? (
          <div className="recording-container">
            <button className="recording-cancel-btn" onClick={cancelRecording} title="Отменить">
              ✕
            </button>
            <div className="recording-indicator">
              <span className="recording-dot"></span>
              <span className="recording-time">{formatRecordingTime(recordingTime)}</span>
            </div>
            <button className="recording-stop-btn" onClick={stopRecording} title="Отправить">
              ➤
            </button>
          </div>
        ) : (
          <>
            <input
              type="file"
              ref={fileInputRef}
              style={{ display: 'none' }}
              accept="image/*,video/*"
              onChange={handleFileSelect}
            />
            <button
              className="attach-button"
              onClick={() => fileInputRef.current?.click()}
              disabled={uploading}
              title="Прикрепить файл"
            >
              📎
            </button>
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
              className="voice-button"
              onMouseDown={() => {
                longPressTimerRef.current = setTimeout(() => {
                  startRecording();
                }, 300);
              }}
              onMouseUp={() => {
                clearTimeout(longPressTimerRef.current);
              }}
              onMouseLeave={() => {
                clearTimeout(longPressTimerRef.current);
              }}
              disabled={uploading}
              title="Зажмите для записи голосового"
            >
              🎤
            </button>
            <button
              className="send-button"
              onClick={handleSend}
              disabled={!inputText.trim() || uploading}
              title="Отправить"
            >
              ➤
            </button>
          </>
        )}
      </div>

      {uploading && (
        <div className="upload-overlay">
          <span>Загрузка...</span>
        </div>
      )}

      {showInfo && (
        <ChatInfo
          chat={chat}
          onClose={() => setShowInfo(false)}
          messagesCount={messages.length}
          onAvatarUpdated={onAvatarUpdated}
          user={user}
        />
      )}
    </div>
  );
};

export default ChatWindow;
