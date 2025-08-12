import axios from 'axios';
import { LoginRequest, LoginResponse } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: `${API_BASE_URL}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const authService = {
  async login(credentials: LoginRequest): Promise<LoginResponse> {
    const formData = new FormData();
    formData.append('username', credentials.username);
    formData.append('password', credentials.password);
    
    const response = await api.post('/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    });
    
    if (response.data.access_token) {
      localStorage.setItem('access_token', response.data.access_token);
    }
    
    return response.data;
  },

  async register(userData: any) {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },

  async getCurrentUser() {
    const response = await api.get('/users/me');
    return response.data;
  },

  logout() {
    localStorage.removeItem('access_token');
  },

  isAuthenticated(): boolean {
    return !!localStorage.getItem('access_token');
  },
};

export const salesService = {
  async getSalesData(params?: any) {
    const response = await api.get('/sales/', { params });
    return response.data;
  },

  async createSalesData(data: any) {
    const response = await api.post('/sales/', data);
    return response.data;
  },

  async getRegions() {
    const response = await api.get('/sales/regions/');
    return response.data;
  },
};

export const anomalyService = {
  async getAnomalies(params?: any) {
    const response = await api.get('/anomalies/', { params });
    return response.data;
  },

  async detectAnomalies(request: any) {
    const response = await api.post('/anomalies/detect', request);
    return response.data;
  },

  async acknowledgeAnomaly(anomalyId: number) {
    const response = await api.put(`/anomalies/${anomalyId}/acknowledge`);
    return response.data;
  },

  async resolveAnomaly(anomalyId: number) {
    const response = await api.put(`/anomalies/${anomalyId}/resolve`);
    return response.data;
  },

  async getAnomalyStats() {
    const response = await api.get('/anomalies/stats/summary');
    return response.data;
  },
};

export default api;