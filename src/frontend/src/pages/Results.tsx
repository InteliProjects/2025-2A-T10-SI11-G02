import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Badge } from '@/components/ui/badge';
import { Loader2, Download, Search, Filter, RefreshCw, ArrowLeft, FileText, RotateCcw, Plus } from 'lucide-react';
import { toast } from 'sonner';
import asyncBatchService, { JobStatus, ResultData, ResultFilters } from '@/services/asyncBatch';
import ViaHeader from '@/components/ViaHeader';
import { useItinerary } from '@/context/ItineraryContext';

export default function ResultsPage() {
  const { jobId } = useParams<{ jobId: string }>();
  const navigate = useNavigate();
  const itinerary = useItinerary();

  // Estado do job
  const [jobStatus, setJobStatus] = useState<JobStatus | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Estado dos resultados
  const [results, setResults] = useState<ResultData[]>([]);
  const [totalResults, setTotalResults] = useState(0);
  const [currentPage, setCurrentPage] = useState(1);
  const [pageSize] = useState(50);
  const [totalPages, setTotalPages] = useState(0);
  const [loadingResults, setLoadingResults] = useState(false);

  // Filtros
  const [filters, setFilters] = useState<ResultFilters>({});
  const [searchTerm, setSearchTerm] = useState('');
  const [riskLevelFilter, setRiskLevelFilter] = useState<string>('todos');
  const [minFraudProb, setMinFraudProb] = useState<string>('');
  const [maxFraudProb, setMaxFraudProb] = useState<string>('');

  // Carrega status inicial do job
  useEffect(() => {
    if (!jobId) {
      setError('ID do job não fornecido');
      setLoading(false);
      return;
    }

    loadJobStatus();
  }, [jobId]);

  // Carrega resultados quando job estiver completo
  useEffect(() => {
    if (jobStatus?.status === 'completed') {
      loadResults();
    }
  }, [jobStatus, currentPage, filters]);

  const loadJobStatus = async () => {
    try {
      setLoading(true);
      const status = await asyncBatchService.getJobStatus(jobId!);
      setJobStatus(status);

      if (status.status === 'processing') {
        // Polling para jobs em processamento
        setTimeout(loadJobStatus, 5000);
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Erro ao carregar status do job');
    } finally {
      setLoading(false);
    }
  };

  const loadResults = async () => {
    try {
      setLoadingResults(true);
      const response = await asyncBatchService.getResultData(
        jobId!,
        currentPage,
        pageSize,
        filters
      );

      setResults(response.data || []);
      setTotalResults(response.total || 0);
      setTotalPages(response.total_pages || 0);
    } catch (err: any) {
      toast.error('Erro ao carregar resultados: ' + (err.response?.data?.detail || err.message));
    } finally {
      setLoadingResults(false);
    }
  };

  const applyFilters = () => {
    const newFilters: ResultFilters = {};

    if (searchTerm.trim()) newFilters.search = searchTerm.trim();
    if (riskLevelFilter && riskLevelFilter !== 'todos') newFilters.risk_level = riskLevelFilter;
    if (minFraudProb) newFilters.min_fraud_prob = parseFloat(minFraudProb);
    if (maxFraudProb) newFilters.max_fraud_prob = parseFloat(maxFraudProb);

    setFilters(newFilters);
    setCurrentPage(1);
  };

  const clearFilters = () => {
    setSearchTerm('');
    setRiskLevelFilter('todos');
    setMinFraudProb('');
    setMaxFraudProb('');
    setFilters({});
    setCurrentPage(1);
  };

  const downloadResults = async () => {
    try {
      const blob = await asyncBatchService.downloadResults(jobId!);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = jobStatus?.result_file || `resultados_${jobId}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);
      
      toast.success('Arquivo baixado com sucesso!');
    } catch (err: any) {
      toast.error('Erro ao baixar arquivo: ' + (err.response?.data?.detail || err.message));
    }
  };

  const resumeJob = async () => {
    if (!jobId) return;
    
    try {
      const result = await asyncBatchService.resumeJob(jobId);
      toast.success(result.message);
      
      // Atualiza o status do job
      await loadJobStatus();
      
    } catch (err: any) {
      toast.error('Erro ao retomar job: ' + (err.response?.data?.detail || err.message));
    }
  };

  // Função para detectar se um job pode precisar ser retomado
  const shouldShowResumeButton = () => {
    if (!jobStatus) return false;
    
    // Sempre mostrar para jobs falhou
    if (jobStatus.status === 'failed') return true;
    
    // Mostrar para jobs processando por mais de 30 minutos
    if (jobStatus.status === 'processing' && jobStatus.started_at) {
      const startTime = new Date(jobStatus.started_at).getTime();
      const now = new Date().getTime();
      const timeDiffMinutes = (now - startTime) / (1000 * 60);
      
      // Se está processando há mais de 30 minutos, pode estar travado
      if (timeDiffMinutes > 30) return true;
    }
    
    // Mostrar se algum stage falhou
    if (jobStatus.stages) {
      const hasFailedStage = Object.values(jobStatus.stages).some(stage => stage.status === 'failed');
      if (hasFailedStage) return true;
    }
    
    // Mostrar para jobs órfãos (sem started_at mas não completed)
    if (jobStatus.status === 'queued' && jobStatus.created_at) {
      const createTime = new Date(jobStatus.created_at).getTime();
      const now = new Date().getTime();
      const timeDiffMinutes = (now - createTime) / (1000 * 60);
      
      // Se está na fila há mais de 10 minutos sem começar, pode estar travado
      if (timeDiffMinutes > 10) return true;
    }
    
    return false;
  };

  const getRiskBadgeVariant = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Alto Risco': return 'destructive';
      case 'Médio Risco': return 'secondary';
      case 'Baixo Risco': return 'default';
      default: return 'outline';
    }
  };

  const formatPercentage = (value: number | null) => {
    return value !== null ? `${value.toFixed(1)}%` : 'N/A';
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleString('pt-BR');
  };

  const getTimeElapsed = () => {
    if (!jobStatus) return '';
    
    const startTime = jobStatus.started_at 
      ? new Date(jobStatus.started_at) 
      : new Date(jobStatus.created_at);
    
    // Se a análise foi concluída, usar completed_at, senão usar o tempo atual
    const endTime = jobStatus.completed_at 
      ? new Date(jobStatus.completed_at) 
      : new Date();
    
    const diffMs = endTime.getTime() - startTime.getTime();
    const diffMinutes = Math.floor(diffMs / (1000 * 60));
    const diffHours = Math.floor(diffMinutes / 60);
    
    if (diffHours > 0) {
      return `${diffHours}h ${diffMinutes % 60}m`;
    }
    return `${diffMinutes}m`;
  };

  const addToItinerary = (result: ResultData) => {
    const artItem = {
      NR_ART: result.NR_ART.toString(),
      TITULO_PRINCIPAL: result.Predicao_Titulo || 'Sem título',
      // Adicionar outros campos úteis
      Nivel_Risco: result.Nivel_Risco,
      Probabilidade_Fraude: result.Probabilidade_Fraude,
      Confianca_Titulo: result.Confianca_Titulo,
      Texto_Analisado: result.Texto_Analisado,
      CREASP: result.CREASP,
      ENDERECO_OBRA: result.ENDERECO_OBRA
    };
    
    itinerary.add(artItem);
    toast.success(`ART ${result.NR_ART} adicionada ao itinerário!`);
  };

  if (loading) {
    return (
      <div className="container mx-auto p-6">
        <div className="flex items-center justify-center min-h-[400px]">
          <div className="text-center">
            <Loader2 className="h-8 w-8 animate-spin mx-auto mb-4" />
            <p className="text-gray-600">Carregando informações do job...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto p-6">
        <Card className="max-w-md mx-auto">
          <CardContent className="p-6 text-center">
            <p className="text-red-600 mb-4">{error}</p>
            <Button onClick={() => navigate('/')} variant="outline">
              <ArrowLeft className="w-4 h-4 mr-2" />
              Voltar ao Início
            </Button>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (!jobStatus) {
    return (
      <div className="container mx-auto p-6">
        <Card className="max-w-md mx-auto">
          <CardContent className="p-6 text-center">
            <p className="text-gray-600">Job não encontrado</p>
            <Button onClick={() => navigate('/')} variant="outline" className="mt-4">
              <ArrowLeft className="w-4 h-4 mr-2" />
              Voltar ao Início
            </Button>
          </CardContent>
        </Card>
      </div>
    );
  }

  return (
    <>
      <ViaHeader />
      <div className="container mx-auto p-6 space-y-6">
        {/* Header */}
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <Button onClick={() => navigate('/')} variant="outline" size="sm">
              <ArrowLeft className="w-4 h-4 mr-2" />
              Voltar
            </Button>
            <div>
              <h1 className="text-2xl font-bold">Resultados da Análise</h1>
            <p className="text-gray-600">{jobStatus.filename}</p>
          </div>
        </div>
        <div className="flex items-center space-x-2">
          <Button onClick={loadJobStatus} variant="outline" size="sm">
            <RefreshCw className="w-4 h-4 mr-2" />
            Atualizar
          </Button>
          {shouldShowResumeButton() && (
            <Button onClick={resumeJob} variant="outline" size="sm">
              <RotateCcw className="w-4 h-4 mr-2" />
              {jobStatus.status === 'failed' 
                ? 'Retomar' 
                : jobStatus.status === 'queued' 
                ? 'Forçar Início' 
                : 'Forçar Retomada'}
            </Button>
          )}
          {jobStatus.status === 'completed' && (
            <>
              {/* Se o email falhou mas job foi concluído, mostrar opção de reenviar email */}
              {jobStatus.stages?.email_notification?.status === 'failed' && (
                <Button onClick={resumeJob} variant="outline" size="sm">
                  <RotateCcw className="w-4 h-4 mr-2" />
                  Reenviar Email
                </Button>
              )}
              <Button onClick={downloadResults} size="sm">
                <Download className="w-4 h-4 mr-2" />
                Baixar CSV
              </Button>
            </>
          )}
        </div>
      </div>

      {/* Status do Job */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <FileText className="w-5 h-5" />
            <span>Status do Processamento</span>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
            <div>
              <p className="text-sm text-gray-600">Status</p>
              <Badge variant={jobStatus.status === 'completed' ? 'default' : 'secondary'}>
                {asyncBatchService.formatStatus(jobStatus.status)}
              </Badge>
            </div>
            <div>
              <p className="text-sm text-gray-600">Progresso</p>
              <p className="font-semibold">{asyncBatchService.calculateTotalProgress(jobStatus.stages)}%</p>
            </div>
            <div>
              <p className="text-sm text-gray-600">Total de Linhas</p>
              <p className="font-semibold">{(jobStatus.total_rows || 0).toLocaleString('pt-BR')}</p>
            </div>
            <div>
              <p className="text-sm text-gray-600">Criado em</p>
              <p className="font-semibold">{formatDate(jobStatus.created_at)}</p>
            </div>
            <div>
              <p className="text-sm text-gray-600">Tempo Decorrido</p>
              <p className="font-semibold">{getTimeElapsed()}</p>
            </div>
          </div>
          
          {jobStatus.completed_at && (
            <div className="mt-4 pt-4 border-t">
              <p className="text-sm text-gray-600">Concluído em: {formatDate(jobStatus.completed_at)}</p>
            </div>
          )}
          
          {jobStatus.error && (
            <div className="mt-4 p-3 bg-red-50 border border-red-200 rounded-md">
              <p className="text-red-800 text-sm">{jobStatus.error}</p>
            </div>
          )}
        </CardContent>
      </Card>

      {/* Status de Falha */}
      {jobStatus.status === 'failed' && (
        <Card className="border-red-200">
          <CardHeader>
            <CardTitle className="text-red-600 flex items-center space-x-2">
              <RotateCcw className="w-5 h-5" />
              <span>Processamento Falhou</span>
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                <p className="text-red-800 font-medium mb-2">Erro:</p>
                <p className="text-red-700 text-sm">{jobStatus.error || 'Erro desconhecido'}</p>
              </div>
              
              <div className="space-y-2">
                <p className="font-medium">Progresso dos Estágios:</p>
                {Object.entries(jobStatus.stages).map(([stageName, stage]) => (
                  <div key={stageName} className="flex justify-between items-center">
                    <span className="text-sm capitalize">{stageName.replace('_', ' ')}</span>
                    <Badge 
                      variant={
                        stage.status === 'completed' ? 'default' : 
                        stage.status === 'failed' ? 'destructive' : 
                        'secondary'
                      }
                    >
                      {stage.status} ({stage.progress}%)
                    </Badge>
                  </div>
                ))}
              </div>
              
              <div className="pt-4 border-t">
                <Button onClick={resumeJob} className="w-full">
                  <RotateCcw className="w-4 h-4 mr-2" />
                  Retomar Processamento
                </Button>
              </div>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Estatísticas dos Resultados */}
      {jobStatus.status === 'completed' && jobStatus.result_summary && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <Card>
            <CardContent className="p-4">
              <div className="text-center">
                <p className="text-2xl font-bold text-blue-600">
                  {(jobStatus.result_summary?.total_analyzed || 0).toLocaleString('pt-BR')}
                </p>
                <p className="text-sm text-gray-600">Total Analisado</p>
                <p className="text-xs text-gray-500 mt-1">
                  {jobStatus.total_rows && jobStatus.result_summary?.total_analyzed 
                    ? (jobStatus.total_rows - jobStatus.result_summary.total_analyzed).toLocaleString('pt-BR')
                    : '0'
                  } sem análise
                </p>
              </div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4">
              <div className="text-center">
                <p className="text-2xl font-bold text-red-600">
                  {jobStatus.result_summary?.total_analyzed 
                    ? ((jobStatus.result_summary.high_risk / jobStatus.result_summary.total_analyzed) * 100).toFixed(1)
                    : '0.0'
                  }%
                </p>
                <p className="text-sm text-gray-600">Alto Risco</p>
                <p className="text-xs text-gray-500 mt-1">
                  {(jobStatus.result_summary?.high_risk || 0).toLocaleString('pt-BR')} casos
                </p>
              </div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4">
              <div className="text-center">
                <p className="text-2xl font-bold text-yellow-600">
                  {jobStatus.result_summary?.total_analyzed 
                    ? ((jobStatus.result_summary.medium_risk / jobStatus.result_summary.total_analyzed) * 100).toFixed(1)
                    : '0.0'
                  }%
                </p>
                <p className="text-sm text-gray-600">Médio Risco</p>
                <p className="text-xs text-gray-500 mt-1">
                  {(jobStatus.result_summary?.medium_risk || 0).toLocaleString('pt-BR')} casos
                </p>
              </div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4">
              <div className="text-center">
                <p className="text-2xl font-bold text-green-600">
                  {jobStatus.result_summary?.total_analyzed 
                    ? ((jobStatus.result_summary.low_risk / jobStatus.result_summary.total_analyzed) * 100).toFixed(1)
                    : '0.0'
                  }%
                </p>
                <p className="text-sm text-gray-600">Baixo Risco</p>
                <p className="text-xs text-gray-500 mt-1">
                  {(jobStatus.result_summary?.low_risk || 0).toLocaleString('pt-BR')} casos
                </p>
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      {/* Filtros e Tabela de Resultados */}
      {jobStatus.status === 'completed' && (
        <Card>
          <CardHeader>
            <CardTitle>Resultados Detalhados</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            {/* Filtros */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 p-4 bg-gray-50 rounded-lg">
              <Input
                placeholder="Buscar por NR_ART ou texto..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="lg:col-span-2"
              />
              <Select value={riskLevelFilter} onValueChange={setRiskLevelFilter}>
                <SelectTrigger>
                  <SelectValue placeholder="Nível de Risco" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="todos">Todos</SelectItem>
                  <SelectItem value="Alto Risco">Alto Risco</SelectItem>
                  <SelectItem value="Médio Risco">Médio Risco</SelectItem>
                  <SelectItem value="Baixo Risco">Baixo Risco</SelectItem>
                </SelectContent>
              </Select>
              <Input
                type="number"
                placeholder="Prob. mín (%)"
                value={minFraudProb}
                onChange={(e) => setMinFraudProb(e.target.value)}
                min="0"
                max="100"
              />
              <Input
                type="number"
                placeholder="Prob. máx (%)"
                value={maxFraudProb}
                onChange={(e) => setMaxFraudProb(e.target.value)}
                min="0"
                max="100"
              />
            </div>
            
            <div className="flex justify-between items-center">
              <div className="flex space-x-2">
                <Button onClick={applyFilters} size="sm">
                  <Filter className="w-4 h-4 mr-2" />
                  Aplicar Filtros
                </Button>
                <Button onClick={clearFilters} variant="outline" size="sm">
                  Limpar
                </Button>
              </div>
              <p className="text-sm text-gray-600">
                {(totalResults || 0).toLocaleString('pt-BR')} resultados
              </p>
            </div>

            {/* Tabela */}
            <div className="border rounded-lg overflow-hidden">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>NR_ART</TableHead>
                    <TableHead>Prob. Fraude</TableHead>
                    <TableHead>Nível Risco</TableHead>
                    <TableHead>Predição Título</TableHead>
                    <TableHead>Conf. Título</TableHead>
                    <TableHead>Pred. Distância</TableHead>
                    <TableHead>CREASP</TableHead>
                    <TableHead>Endereço da Obra</TableHead>
                    <TableHead>Texto Analisado</TableHead>
                    <TableHead>Ações</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {loadingResults ? (
                    <TableRow>
                      <TableCell colSpan={10} className="text-center py-8">
                        <Loader2 className="h-6 w-6 animate-spin mx-auto mb-2" />
                        <p>Carregando resultados...</p>
                      </TableCell>
                    </TableRow>
                  ) : (results || []).length === 0 ? (
                    <TableRow>
                      <TableCell colSpan={10} className="text-center py-8">
                        <p className="text-gray-500">Nenhum resultado encontrado</p>
                      </TableCell>
                    </TableRow>
                  ) : (
                    (results || []).map((result, index) => (
                      <TableRow key={index}>
                        <TableCell className="font-mono">{result.NR_ART}</TableCell>
                        <TableCell>
                          <span className={`font-semibold ${
                            result.Probabilidade_Fraude && result.Probabilidade_Fraude > 70 
                              ? 'text-red-600' 
                              : result.Probabilidade_Fraude && result.Probabilidade_Fraude > 40 
                                ? 'text-yellow-600' 
                                : 'text-green-600'
                          }`}>
                            {formatPercentage(result.Probabilidade_Fraude)}
                          </span>
                        </TableCell>
                        <TableCell>
                          <Badge variant={getRiskBadgeVariant(result.Nivel_Risco)}>
                            {result.Nivel_Risco.replace(/ Risco$/, '')}
                          </Badge>
                        </TableCell>
                        <TableCell>{result.Predicao_Titulo}</TableCell>
                        <TableCell>{formatPercentage(result.Confianca_Titulo)}</TableCell>
                        <TableCell>{formatPercentage(result.Predicao_Distancia)}</TableCell>
                        <TableCell className="font-mono text-sm">
                          {result.CREASP || 'N/A'}
                        </TableCell>
                        <TableCell className="max-w-40 truncate" title={result.ENDERECO_OBRA || 'N/A'}>
                          {result.ENDERECO_OBRA || 'N/A'}
                        </TableCell>
                        <TableCell className="max-w-xs truncate" title={result.Texto_Analisado}>
                          {result.Texto_Analisado}
                        </TableCell>
                        <TableCell>
                          <Button
                            onClick={() => addToItinerary(result)}
                            disabled={itinerary.contains(result.NR_ART.toString())}
                            size="sm"
                            variant="outline"
                            className="w-8 h-8 p-0"
                            title={itinerary.contains(result.NR_ART.toString()) ? 'Já está no itinerário' : 'Adicionar ao itinerário'}
                          >
                            <Plus className="w-4 h-4" />
                          </Button>
                        </TableCell>
                      </TableRow>
                    ))
                  )}
                </TableBody>
              </Table>
            </div>

            {/* Paginação */}
            {(totalPages || 0) > 1 && (
              <div className="flex justify-center items-center space-x-2">
                <Button
                  onClick={() => setCurrentPage(prev => Math.max(1, prev - 1))}
                  disabled={currentPage === 1}
                  variant="outline"
                  size="sm"
                >
                  Anterior
                </Button>
                <span className="text-sm text-gray-600">
                  Página {currentPage} de {totalPages || 0}
                </span>
                <Button
                  onClick={() => setCurrentPage(prev => Math.min(totalPages || 0, prev + 1))}
                  disabled={currentPage === (totalPages || 0)}
                  variant="outline"
                  size="sm"
                >
                  Próxima
                </Button>
              </div>
            )}
          </CardContent>
        </Card>
      )}

      {/* Job em Processamento */}
      {jobStatus.status === 'processing' && (
        <Card>
          <CardContent className="p-6 text-center">
            <Loader2 className="h-8 w-8 animate-spin mx-auto mb-4" />
            <h3 className="text-lg font-semibold mb-2">Processamento em Andamento</h3>
            <p className="text-gray-600 mb-4">
              Seu arquivo está sendo processado. Você receberá um email quando a análise estiver concluída.
            </p>
            <div className="space-y-2 mb-4">
              {Object.entries(jobStatus.stages).map(([stageName, stage]) => (
                <div key={stageName} className="flex justify-between items-center">
                  <span className="text-sm capitalize">{stageName.replace('_', ' ')}</span>
                  <Badge 
                    variant={
                      stage.status === 'completed' ? 'default' : 
                      stage.status === 'failed' ? 'destructive' : 
                      'secondary'
                    }
                  >
                    {stage.status} ({stage.progress}%)
                  </Badge>
                </div>
              ))}
            </div>
            
            {/* Mostrar botão de resume se job pode estar travado */}
            {shouldShowResumeButton() && (
              <div className="pt-4 border-t">
                <Button onClick={resumeJob} className="w-full" variant="outline">
                  <RotateCcw className="w-4 h-4 mr-2" />
                  {(() => {
                    const timeDiff = jobStatus.started_at 
                      ? (new Date().getTime() - new Date(jobStatus.started_at).getTime()) / (1000 * 60)
                      : 0;
                    
                    if (timeDiff > 45) return 'Forçar Retomada (Job pode estar travado há 45+ min)';
                    if (timeDiff > 30) return 'Forçar Retomada (Job pode estar travado há 30+ min)';
                    return 'Forçar Retomada (Job pode estar travado)';
                  })()}
                </Button>
              </div>
            )}
          </CardContent>
        </Card>
      )}
      </div>
    </>
  );
}