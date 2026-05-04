import axios from 'axios';

const AUTH_API = 'http://localhost:8085/api/auth';
const CHAT_API = 'http://localhost:8082/api/chats';
const MESSAGE_API = 'http://localhost:8083/api/messages';
const NOTIFICATION_API = 'http://localhost:8084/api/notifications';

const getAuthHeader = () => {
  const token = localStorage.getItem('token');
  return token ? { Authorization: `Bearer ${token}` } : {};
};

const getUserId = () => localStorage.getItem('userId');

// Auth
export const register = (username, email, password) =>
  axios.post(`${AUTH_API}/register`, { username, email, password });

export const login = (username, password) =>
  axios.post(`${AUTH_API}/login`, { username, password });

export const getUserById = (id) =>
  axios.get(`${AUTH_API}/users/${id}`, { headers: getAuthHeader() });

export const getUserByUsername = (username) =>
  axios.get(`${AUTH_API}/users/username/${username}`, { headers: getAuthHeader() });

// Chats
export const createChat = (name, type, participantIds) =>
  axios.post(CHAT_API, { name, type, participantIds }, {
    headers: { ...getAuthHeader(), 'X-User-Id': getUserId() }
  });

export const getUserChats = () =>
  axios.get(CHAT_API, {
    headers: { ...getAuthHeader(), 'X-User-Id': getUserId() }
  });

export const getChatById = (chatId) =>
  axios.get(`${CHAT_API}/${chatId}`, { headers: getAuthHeader() });

export const addParticipant = (chatId, userId) =>
  axios.post(`${CHAT_API}/${chatId}/participants/${userId}`, null, {
    headers: getAuthHeader()
  });

// Messages
export const getChatHistory = (chatRoomId, page = 0, size = 50) =>
  axios.get(`${MESSAGE_API}/chat/${chatRoomId}?page=${page}&size=${size}`, {
    headers: getAuthHeader()
  });

export const searchMessages = (chatRoomId, keyword) =>
  axios.get(`${MESSAGE_API}/chat/${chatRoomId}/search?keyword=${keyword}`, {
    headers: getAuthHeader()
  });

// Notifications
export const getNotifications = () =>
  axios.get(NOTIFICATION_API, { headers: getAuthHeader() });

export const getUnreadNotifications = () =>
  axios.get(`${NOTIFICATION_API}/unread`, { headers: getAuthHeader() });

export const markNotificationRead = (id) =>
  axios.put(`${NOTIFICATION_API}/${id}/read`, null, { headers: getAuthHeader() });
