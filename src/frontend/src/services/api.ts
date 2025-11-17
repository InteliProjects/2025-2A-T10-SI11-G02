
// src/frontend/src/services/api.ts
import axios from "axios";

const API_BASE = "http://localhost:8000";

// Configure axios with default timeout
const apiClient = axios.create({
  baseURL: API_BASE,
  timeout: 60000, // 1 minuto para requests normais
});

// Separate client for long-running operations
const longRunningApiClient = axios.create({
  baseURL: API_BASE,
  timeout: 600000, // 10 minutos para operações longas
});

export const getArts = async (page = 1, page_size = 10) => {
  const response = await apiClient.get(`/arts?page=${page}&page_size=${page_size}`, {
    transformResponse: [function (data) {
      // Custom JSON parse to force NR_ART as string
      return JSON.parse(data, (key, value) => {
        if (key === 'NR_ART' && typeof value === 'number') {
          return value.toString();
        }
        return value;
      });
    }]
  });
  return response.data;
};

export const getPredictionById = async (id: string | number) => {
  const response = await apiClient.get(`/prediction/${id}`);
  return response.data;
};

export const getPredictionProbabilities = async (id: string | number) => {
  const response = await apiClient.get(`/prediction/proba/${id}`);
  return response.data;
}

export const sendRoteiro = async (arts: (string|number)[], email: string) => {
  const response = await apiClient.post(`/enviar-roteiro`, {
    arts,
    email
  });
  return response.data;
};

export const getArtById = async (id: string | number) => {
  const response = await apiClient.get(`/arts/${id}`);
  return response.data;
};

export const personalizedPrediction = async(text:string) => {
    const response = await apiClient.post(`/prediction/personalized`, { text });
    return response.data;
}

// Função para predições de distância que podem demorar mais
export const distancePrediction = async (nr_arts: (string|number)[]) => {
  const response = await longRunningApiClient.post(`/distance/prediction`, { nr_arts });
  return response.data;
}