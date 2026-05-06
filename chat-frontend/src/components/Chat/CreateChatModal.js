import React, { useState, useEffect } from 'react';
import { createChat, getUserByUsername, getAllUsers } from '../../services/api';
import Avatar from './Avatar';
import './CreateChatModal.css';

const CreateChatModal = ({ onClose, onChatCreated, user }) => {
  const [chatName, setChatName] = useState('');
  const [chatType, setChatType] = useState('GROUP');
  const [participantInput, setParticipantInput] = useState('');
  const [participants, setParticipants] = useState([]);
  const [allUsers, setAllUsers] = useState([]);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    getAllUsers()
      .then(res => {
        const users = res.data.filter(u => String(u.id) !== String(user.userId));
        setAllUsers(users);
      })
      .catch(err => console.error('Failed to load users:', err));
  }, [user.userId]);

  const addParticipant = async () => {
    const username = participantInput.trim();
    if (!username) return;
    if (username === user.username) {
      setError('Вы будете добавлены автоматически');
      return;
    }
    if (participants.find(p => p.username === username)) {
      setError('Пользователь уже добавлен');
      return;
    }

    try {
      const res = await getUserByUsername(username);
      setParticipants([...participants, { id: res.data.id, username: res.data.username }]);
      setParticipantInput('');
      setError('');
    } catch {
      setError('Пользователь не найден');
    }
  };

  const addParticipantFromList = (userToAdd) => {
    if (participants.find(p => p.id === userToAdd.id)) return;
    setParticipants([...participants, { id: userToAdd.id, username: userToAdd.username }]);
    setError('');
  };

  const removeParticipant = (id) => {
    setParticipants(participants.filter(p => p.id !== id));
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      addParticipant();
    }
  };

  const handleCreate = async () => {
    if (!chatName.trim()) {
      setError('Введите название чата');
      return;
    }

    setLoading(true);
    try {
      const participantIds = [
        parseInt(user.userId),
        ...participants.map(p => p.id)
      ];

      const res = await createChat(chatName.trim(), chatType, participantIds);
      onChatCreated(res.data);
      onClose();
    } catch (err) {
      setError(err.response?.data?.message || 'Ошибка создания чата');
    } finally {
      setLoading(false);
    }
  };

  const availableUsers = allUsers.filter(
    u => !participants.find(p => p.id === u.id)
  );

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal" onClick={e => e.stopPropagation()}>
        <div className="modal-header">
          <h2>Новый чат</h2>
          <button className="modal-close" onClick={onClose}>&times;</button>
        </div>

        <div className="modal-body">
          {error && <div className="auth-error">{error}</div>}

          <div className="form-group">
            <label>Название чата</label>
            <input
              type="text"
              className="form-input"
              placeholder="Например: Рабочий чат"
              value={chatName}
              onChange={(e) => setChatName(e.target.value)}
            />
          </div>

          <div className="form-group">
            <label>Тип чата</label>
            <div className="type-selector">
              <div
                className={`type-option ${chatType === 'PRIVATE' ? 'selected' : ''}`}
                onClick={() => setChatType('PRIVATE')}
              >
                👤 Личный
              </div>
              <div
                className={`type-option ${chatType === 'GROUP' ? 'selected' : ''}`}
                onClick={() => setChatType('GROUP')}
              >
                👥 Групповой
              </div>
            </div>
          </div>

          <div className="form-group">
            <label>Добавить по имени</label>
            <div style={{ display: 'flex', gap: '8px' }}>
              <input
                type="text"
                className="form-input"
                placeholder="Имя пользователя"
                value={participantInput}
                onChange={(e) => setParticipantInput(e.target.value)}
                onKeyDown={handleKeyDown}
                style={{ flex: 1 }}
              />
              <button className="btn-create" onClick={addParticipant} type="button">
                +
              </button>
            </div>
          </div>

          {participants.length > 0 && (
            <div className="selected-participants">
              <label className="participants-label">Выбранные участники:</label>
              <div className="participants-chips">
                {participants.map(p => (
                  <span key={p.id} className="participant-chip">
                    {p.username}
                    <span
                      onClick={() => removeParticipant(p.id)}
                      className="chip-remove"
                    >
                      ×
                    </span>
                  </span>
                ))}
              </div>
            </div>
          )}

          {availableUsers.length > 0 && (
            <div className="form-group">
              <label>Доступные пользователи</label>
              <div className="users-list">
                {availableUsers.map(u => (
                  <div
                    key={u.id}
                    className="user-list-item"
                    onClick={() => addParticipantFromList(u)}
                  >
                    <Avatar name={u.username} size={36} />
                    <div className="user-list-info">
                      <span className="user-list-name">{u.username}</span>
                      <span className="user-list-email">{u.email}</span>
                    </div>
                    <span className="user-list-add">+</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        <div className="modal-footer">
          <button className="btn-cancel" onClick={onClose}>Отмена</button>
          <button
            className="btn-create"
            onClick={handleCreate}
            disabled={loading || !chatName.trim()}
          >
            {loading ? 'Создание...' : 'Создать'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default CreateChatModal;
