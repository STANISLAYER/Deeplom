import React, { useState } from 'react';
import { createChat } from '../../services/api';
import { getUserByUsername } from '../../services/api';
import './CreateChatModal.css';

const CreateChatModal = ({ onClose, onChatCreated, user }) => {
  const [chatName, setChatName] = useState('');
  const [chatType, setChatType] = useState('GROUP');
  const [participantInput, setParticipantInput] = useState('');
  const [participants, setParticipants] = useState([]);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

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

  const removeParticipant = (username) => {
    setParticipants(participants.filter(p => p.username !== username));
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
            <label>Добавить участников</label>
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
            <p className="participant-help">Введите имя и нажмите Enter или +</p>
          </div>

          {participants.length > 0 && (
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginBottom: '16px' }}>
              {participants.map(p => (
                <span
                  key={p.id}
                  style={{
                    padding: '4px 12px',
                    background: 'var(--accent-light)',
                    color: 'var(--accent)',
                    borderRadius: '16px',
                    fontSize: '13px',
                    fontWeight: 500,
                    display: 'flex',
                    alignItems: 'center',
                    gap: '6px'
                  }}
                >
                  {p.username}
                  <span
                    onClick={() => removeParticipant(p.username)}
                    style={{ cursor: 'pointer', fontWeight: 700 }}
                  >
                    ×
                  </span>
                </span>
              ))}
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
