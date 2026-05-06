import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Auth from './components/Auth/Auth';
import ChatPage from './components/Chat/ChatPage';
import './styles/global.css';

function App() {
  const [user, setUser] = useState(null);

  useEffect(() => {
    // Restore session from sessionStorage (per-tab)
    const token = sessionStorage.getItem('token');
    const username = sessionStorage.getItem('username');
    const userId = sessionStorage.getItem('userId');
    const role = sessionStorage.getItem('role');

    if (token && username && userId) {
      setUser({ token, username, userId, role });
    }

    // Restore theme (shared across tabs)
    const theme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', theme);
  }, []);

  const handleLogin = (userData) => {
    setUser(userData);
  };

  const handleLogout = () => {
    setUser(null);
    sessionStorage.clear();
  };

  return (
    <Router>
      <Routes>
        <Route
          path="/login"
          element={
            user ? <Navigate to="/chat" /> : <Auth onLogin={handleLogin} />
          }
        />
        <Route
          path="/chat"
          element={
            user ? <ChatPage user={user} onLogout={handleLogout} /> : <Navigate to="/login" />
          }
        />
        <Route
          path="*"
          element={<Navigate to={user ? '/chat' : '/login'} />}
        />
      </Routes>
    </Router>
  );
}

export default App;
