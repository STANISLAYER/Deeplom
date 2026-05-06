import React, { useState, useEffect, useRef } from 'react';
import Avatar from './Avatar';
import { getUserById, uploadFile, updateChatAvatar } from '../../services/api';
import './ChatInfo.css';

const ChatInfo = ({ chat, onClose, messagesCount, onAvatarUpdated, user }) => {
  const [participants, setParticipants] = useState([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const fileInputRef = useRef(null);

  useEffect(() => {
    if (!chat || !chat.participantIds) return;

    const loadParticipants = async () => {
      setLoading(true);
      const results = [];
      for (const id of chat.participantIds) {
        try {
          const res = await getUserById(id);
          results.push(res.data);
        } catch {
          results.push({ id, username: `User #${id}`, email: '' });
        }
      }
      setParticipants(results);
      setLoading(false);
    };

    loadParticipants();
  }, [chat]);

  const handleAvatarUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setUploading(true);
    try {
      const res = await uploadFile(file);
      const fileUrl = res.data.url;
      const fullUrl = `http://localhost:8083${fileUrl}`;
      await updateChatAvatar(chat.id, fullUrl);
      if (onAvatarUpdated) onAvatarUpdated(chat.id, fullUrl);
    } catch (err) {
      console.error('Failed to upload avatar:', err);
      alert('Ошибка загрузки фото');
    } finally {
      setUploading(false);
      e.target.value = '';
    }
  };

  if (!chat) return null;

  const formatDate = (timestamp) => {
    if (!timestamp) return 'Неизвестно';
    const date = new Date(timestamp);
    return date.toLocaleDateString('ru-RU', {
      day: 'numeric',
      month: 'long',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const owner = participants.find(p => p.id === chat.creatorId);
  const isOwner = String(chat.creatorId) === String(user?.userId);

  return (
    <>
      <div className="chat-info-overlay" onClick={onClose} />
      <div className="chat-info-panel">
        <div className="chat-info-header">
          <button onClick={onClose}>✕</button>
          <h3>Информация о чате</h3>
        </div>

        <div className="chat-info-body">
          <div className="chat-info-avatar-section">
            <div
              className={`chat-info-avatar-wrapper ${isOwner ? 'editable' : ''}`}
              onClick={() => isOwner && fileInputRef.current?.click()}
            >
              <Avatar name={chat.name} size={80} imageUrl={chat.avatarUrl} />
              {isOwner && (
                <div className="chat-info-avatar-overlay">
                  {uploading ? '...' : '📷'}
                </div>
              )}
            </div>
            {isOwner && (
              <input
                type="file"
                ref={fileInputRef}
                style={{ display: 'none' }}
                accept="image/*"
                onChange={handleAvatarUpload}
              />
            )}
            <div className="chat-info-name">{chat.name}</div>
            <span className="chat-info-type-badge">
              {chat.type === 'GROUP' ? '👥 Групповой чат' : '👤 Личный чат'}
            </span>
          </div>

          {/* Details */}
          <div className="chat-info-section">
            <div className="chat-info-section-title">Детали</div>

            <div className="chat-info-row">
              <div className="chat-info-row-icon">👑</div>
              <div className="chat-info-row-content">
                <div className="chat-info-row-label">Владелец</div>
                <div className="chat-info-row-value">
                  {owner ? owner.username : 'Загрузка...'}
                </div>
              </div>
            </div>

            <div className="chat-info-row">
              <div className="chat-info-row-icon">📅</div>
              <div className="chat-info-row-content">
                <div className="chat-info-row-label">Дата создания</div>
                <div className="chat-info-row-value">{formatDate(chat.createdAt)}</div>
              </div>
            </div>

          </div>

          {/* Stats */}
          <div className="chat-info-section">
            <div className="chat-info-section-title">Статистика</div>
            <div className="chat-info-stats">
              <div className="chat-info-stat">
                <div className="chat-info-stat-value">{chat.participantIds?.length || 0}</div>
                <div className="chat-info-stat-label">Участников</div>
              </div>
              <div className="chat-info-stat">
                <div className="chat-info-stat-value">{messagesCount}</div>
                <div className="chat-info-stat-label">Сообщений</div>
              </div>
            </div>
          </div>

          {/* Participants */}
          <div className="chat-info-section">
            <div className="chat-info-section-title">
              Участники ({chat.participantIds?.length || 0})
            </div>
            {loading ? (
              <div style={{ color: 'var(--text-secondary)', fontSize: '14px' }}>
                Загрузка...
              </div>
            ) : (
              participants.map(p => (
                <div key={p.id} className="chat-info-participant">
                  <Avatar name={p.username} size={40} />
                  <div className="chat-info-participant-info">
                    <div className="chat-info-participant-name">{p.username}</div>
                    <div className="chat-info-participant-role">
                      {p.email || 'Нет email'}
                    </div>
                  </div>
                  {p.id === chat.creatorId && (
                    <span className="chat-info-participant-badge">Владелец</span>
                  )}
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </>
  );
};

export default ChatInfo;
