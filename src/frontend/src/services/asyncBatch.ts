import axios from 'axios';

const API_BASE = "http://localhost:8000";

// Cliente para operações assíncronas
const asyncApiClient = axios.create({
  baseURL: API_BASE,
  timeout: 900000, // 15 minutos para uploads grandes
});

export interface JobStatus {
  job_id: string;
  filename: string;
  email: string;
  status: 'queued' | 'processing' | 'completed' | 'failed' | 'cancelled';
  created_at: string;
  started_at?: string;
  completed_at?: string;
  total_rows: number;
  progress: number;
  error?: string;
  result_file?: string;
  result_summary?: {
    total_analyzed: number;
    high_risk: number;
    medium_risk: number;
    low_risk: number;
    has_distance_analysis: boolean;
  };
  stages: {
    file_validation: { status: string; progress: number };
    distance_analysis: { status: string; progress: number };
    text_analysis: { status: string; progress: number };
    file_generation: { status: string; progress: number };
    email_notification: { status: string; progress: number };
  };
}

export interface ResultData {
  NR_ART: string;
  Probabilidade_Fraude: number | null;
  Nivel_Risco: string;
  Predicao_Titulo: string;
  Confianca_Titulo: number | null;
  Predicao_Distancia: number | null;
  Texto_Analisado: string;
  CREASP: string | null;
  ENDERECO_OBRA: string | null;
}

export interface ResultsResponse {
  data: ResultData[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface ResultFilters {
  search?: string;
  risk_level?: string;
  min_fraud_prob?: number;
  max_fraud_prob?: number;
}

class AsyncBatchService {
  /**
   * Submete um arquivo para processamento assíncrono
   */
  async submitJob(file: File, email: string, filename?: string, onProgress?: (progress: number) => void): Promise<{
    success: boolean;
    job_id: string;
    message: string;
    estimated_time: string;
    email_notification: boolean;
  }> {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('email', email);
    if (filename) {
      formData.append('filename', filename);
    }

    const response = await asyncApiClient.post('/async-batch/submit', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      timeout: 600000, // 10 minutos para upload de arquivos grandes
      onUploadProgress: (progressEvent) => {
        if (onProgress && progressEvent.total) {
          const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
          onProgress(percentCompleted);
        }
      },
    });

    return response.data;
  }

  /**
   * Obtém o status de um job
   */
  async getJobStatus(jobId: string): Promise<JobStatus> {
    const response = await asyncApiClient.get(`/async-batch/status/${jobId}`);
    return response.data;
  }

  /**
   * Lista jobs com paginação e filtros
   */
  async listJobs(status?: string, limit = 50, offset = 0): Promise<{
    jobs: JobStatus[];
    total: number;
    limit: number;
    offset: number;
  }> {
    const params = new URLSearchParams();
    if (status) params.append('status', status);
    params.append('limit', limit.toString());
    params.append('offset', offset.toString());

    const response = await asyncApiClient.get(`/async-batch/jobs?${params}`);
    return response.data;
  }

  /**
   * Cancela um job
   */
  async cancelJob(jobId: string): Promise<{ success: boolean; message: string }> {
    const response = await asyncApiClient.delete(`/async-batch/jobs/${jobId}`);
    return response.data;
  }

  /**
   * Obtém informações sobre os resultados de um job
   */
  async getJobResults(jobId: string): Promise<{
    job_id: string;
    filename: string;
    status: string;
    completed_at: string;
    result_file: string;
    summary: JobStatus['result_summary'];
    download_url: string;
  }> {
    const response = await asyncApiClient.get(`/async-batch/results/${jobId}`);
    return response.data;
  }

  /**
   * Obtém dados paginados dos resultados com filtros
   */
  async getResultData(
    jobId: string,
    page = 1,
    pageSize = 100,
    filters: ResultFilters = {}
  ): Promise<ResultsResponse> {
    const params = new URLSearchParams();
    params.append('page', page.toString());
    params.append('page_size', pageSize.toString());

    if (filters.search) params.append('search', filters.search);
    if (filters.risk_level) params.append('risk_level', filters.risk_level);
    if (filters.min_fraud_prob !== undefined) {
      params.append('min_fraud_prob', filters.min_fraud_prob.toString());
    }
    if (filters.max_fraud_prob !== undefined) {
      params.append('max_fraud_prob', filters.max_fraud_prob.toString());
    }

    const response = await asyncApiClient.get(`/async-batch/results/${jobId}/data?${params}`);
    
    // Mapear a resposta da API para o formato esperado pelo frontend
    const apiResponse = response.data;
    return {
      data: apiResponse.results || [],
      total: apiResponse.pagination?.total_rows || 0,
      page: apiResponse.pagination?.page || page,
      page_size: apiResponse.pagination?.page_size || pageSize,
      total_pages: apiResponse.pagination?.total_pages || 0
    };
  }

  /**
   * Faz download do arquivo CSV de resultados
   */
  async downloadResults(jobId: string): Promise<Blob> {
    const response = await asyncApiClient.get(`/async-batch/download/${jobId}`, {
      responseType: 'blob',
    });
    return response.data;
  }

  /**
   * Gera URL para download direto
   */
  getDownloadUrl(jobId: string): string {
    return `${asyncApiClient.defaults.baseURL}/async-batch/download/${jobId}`;
  }

  /**
   * Obtém status do worker
   */
  async getWorkerStatus(): Promise<{
    is_running: boolean;
    current_job: string | null;
    worker_thread_alive: boolean;
  }> {
    const response = await asyncApiClient.get('/async-batch/worker/status');
    return response.data;
  }

  /**
   * Reinicia o worker (admin)
   */
  async restartWorker(): Promise<{ success: boolean; message: string }> {
    const response = await asyncApiClient.post('/async-batch/worker/restart');
    return response.data;
  }

  /**
   * Helper para formatar tempo estimado
   */
  formatEstimatedTime(rows: number): string {
    const minutes = Math.max(5, Math.ceil(rows / 1000));
    if (minutes < 60) {
      return `${minutes} minutos`;
    } else {
      const hours = Math.floor(minutes / 60);
      const remainingMinutes = minutes % 60;
      return `${hours}h ${remainingMinutes}min`;
    }
  }

  /**
   * Helper para formatar status em português
   */
  formatStatus(status: string): string {
    const statusMap: Record<string, string> = {
      queued: 'Na fila',
      processing: 'Processando',
      completed: 'Concluído',
      failed: 'Falhou',
      cancelled: 'Cancelado',
    };
    return statusMap[status] || status;
  }

  /**
   * Helper para calcular progresso total do job
   */
  calculateTotalProgress(stages: JobStatus['stages']): number {
    const stageWeights = {
      file_validation: 10,
      distance_analysis: 30,
      text_analysis: 30,
      file_generation: 20,
      email_notification: 10,
    };

    let totalProgress = 0;
    let totalWeight = 0;

    for (const [stageName, stage] of Object.entries(stages)) {
      const weight = stageWeights[stageName as keyof typeof stageWeights] || 20;
      totalProgress += (stage.progress * weight) / 100;
      totalWeight += weight;
    }

    return Math.round((totalProgress / totalWeight) * 100);
  }
  
  // Retoma um job falhado
  async resumeJob(jobId: string): Promise<{success: boolean, message: string}> {
    const response = await asyncApiClient.post(`/async-batch/resume/${jobId}`);
    return response.data;
  }
}

export default new AsyncBatchService();