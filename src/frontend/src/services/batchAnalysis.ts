import axios from 'axios';

const API_BASE = "http://localhost:8000";

// Create a dedicated axios instance for batch analysis with extended timeout
const batchApiClient = axios.create({
  baseURL: API_BASE,
  timeout: 1800000, // 30 minutos para análise em lote de arquivos grandes
});

export interface BatchAnalysisResult {
  nr_art: string;
  text_analyzed: string;
  title_prediction: Array<{ label: string; score: number }>;
  distance_prediction: number | null;
  final_fraud_probability: number | null;
  risk_level: string;
}

export interface BatchAnalysisResponse {
  filename: string;
  total_rows_processed: number;
  total_rows_in_file: number;
  has_distance_analysis: boolean;
  results: BatchAnalysisResult[];
}

export const analyzeBatchFile = async (
  file: File, 
  onProgress?: (progress: number) => void
): Promise<BatchAnalysisResponse> => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await batchApiClient.post(`/batch/analyze`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
    onUploadProgress: (progressEvent) => {
      if (onProgress && progressEvent.total) {
        const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
        onProgress(percentCompleted);
      }
    },
  });

  return response.data;
};