import React, { useState } from 'react';
import AuthContext from './AuthContext';
import axios from 'axios';

// Defina a URL da API do backend
const API_URL = 'http://localhost:8000/api/auth/token/'; // A URL do backend para obtenção do token JWT

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('token') || '');
  const [loading, setLoading] = useState(false);

  // Função de login
  const login = async (username, password) => {
    try {
      const response = await axios.post('http://localhost:8000/api/auth/token/', {
        username,
        password,
      });

      const { access } = response.data; // Obtemos o token de acesso do backend
      setToken(access); // Atualiza o estado com o token
      localStorage.setItem('token', access); // Armazena o token no localStorage

      // Configura o axios para enviar o token nas requisições subsequentes
      axios.defaults.headers.common['Authorization'] = `Bearer ${access}`;

      setUser({
        id: 1,
        username: username,
        email: 'demos@example.com',
        first_name: 'Demos',
        last_name: 'Users',
      });

      return { success: true }; // Retorna sucesso
    } catch (error) {
      console.error('Login error:', error);
      return { success: false, error: 'Erro ao realizar login' }; // Erro no login
    }
  };


  // Função de logout
  const logout = () => {
    setUser(null);
    setToken('');
    localStorage.removeItem('token');
    delete axios.defaults.headers.common['Authorization']; // Remove o token do axios
  };

  const isAuthenticated = !!token; // Verifica se o token existe, ou seja, se o usuário está autenticado

  return (
    <AuthContext.Provider value={{ user, token, login, logout, loading, isAuthenticated }}>
      {children}
    </AuthContext.Provider>
  );
};
