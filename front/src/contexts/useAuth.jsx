import { useContext } from 'react';
import AuthContext from './AuthContext';

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }

  const { user, token, login, logout, loading, isAuthenticated } = context;

  return {
    user,
    token,
    login,
    logout,
    loading,
    isAuthenticated,
  };
};
