import React, { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogDescription } from '@/components/ui/dialog';
import Spinner from '@/components/ui/Spinner';
import ViaHeader from '@/components/ViaHeader';
import { extractTextFromFile } from '@/services/extractText';
import { personalizedPrediction } from '@/services/api';
import { analyzeBatchFile, BatchAnalysisResponse } from '@/services/batchAnalysis';
import asyncBatchService from '@/services/asyncBatch';
import PredictionTable from '@/components/PredictionTable';
import BatchResults from '@/components/BatchResults';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Upload, FileText, Database, Info, FileSpreadsheet, Mail, Clock, AlertTriangle } from 'lucide-react';
import { toast } from 'sonner';
import { useNavigate } from 'react-router-dom';

export default function CheckFraud() {
  const navigate = useNavigate();
  
  // Estados para análise individual
  const [titulo, setTitulo] = useState('');
  const [descricao, setDescricao] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<string | null>(null);
  const [predictions, setPredictions] = useState<any[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [toggleText, setToggleText] = useState(true);

  // Estados para análise em lote
  const [batchFile, setBatchFile] = useState<File | null>(null);
  const [batchLoading, setBatchLoading] = useState(false);
  const [batchResults, setBatchResults] = useState<BatchAnalysisResponse | null>(null);
  const [batchError, setBatchError] = useState<string | null>(null);
  const [uploadProgress, setUploadProgress] = useState<number>(0);
  const [processingMessage, setProcessingMessage] = useState<string>('');

  // Estados para processamento assíncrono
  const [email, setEmail] = useState('');
  const [showAsyncDialog, setShowAsyncDialog] = useState(false);
  const [fileRowCount, setFileRowCount] = useState<number | null>(null);
  const [asyncLoading, setAsyncLoading] = useState(false);

  // Threshold para processamento assíncrono (1000 linhas)
  const ASYNC_THRESHOLD = 1000;

  // Determina se deve usar processamento assíncrono
  const shouldUseAsyncProcessing = (file: File | null, rowCount: number | null): boolean => {
    if (!file || rowCount === null) return false;
    
    const fileSizeMB = file.size / (1024 * 1024);
    
    // Critérios para assíncrono:
    // 1. Mais de 1000 linhas estimadas, OU
    // 2. Arquivo maior que 10MB (fallback)
    return rowCount > ASYNC_THRESHOLD || fileSizeMB > 10;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);
    setError(null);
    try {
      // Chama a API de análise passando descricao e titulo
      const response = await personalizedPrediction(descricao);
      setLoading(false);
      setResult(null);
      setError(null);
      setDescricao(response.text || descricao);
      if (Array.isArray(response.prediction) && response.prediction.length > 0) {
        setPredictions(response.prediction);
      } else {
        setPredictions(null);
        setResult('Análise concluída, mas sem predição retornada.');
      }
    } catch (err: any) {
      setLoading(false);
      setPredictions(null);
      setError('Erro ao analisar a ART.');
    }
  };

  // Extrai texto assim que o arquivo é selecionado
  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const selected = e.target.files?.[0] || null;
    setFile(selected);
    setDescricao('');
    setResult(null);
    setPredictions(null);
    setError(null);
    if (selected) {
      setLoading(true);
      try {
        const texto = await extractTextFromFile(selected);
        console.log('[CheckFraud] Texto extraído do arquivo:', texto);
        setDescricao(texto);
      } catch {
        setError('Erro ao extrair texto do arquivo.');
      }
      setLoading(false);
    }
  };

  // Função para análise em lote
  const handleBatchFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const selected = e.target.files?.[0] || null;
    setBatchFile(selected);
    setBatchResults(null);
    setBatchError(null);
    setFileRowCount(null);

    // Se arquivo foi selecionado, estimar número de linhas
    if (selected) {
      try {
        const rowCount = await estimateFileRowCount(selected);
        setFileRowCount(rowCount);
        
        // Usa a função helper para determinar se precisa de processamento assíncrono
        if (shouldUseAsyncProcessing(selected, rowCount)) {
          console.log(`Arquivo grande detectado: ${rowCount.toLocaleString()} linhas estimadas, ${(selected.size / (1024 * 1024)).toFixed(1)} MB`);
          setShowAsyncDialog(true);
        }
      } catch (err) {
        console.error('Erro ao estimar tamanho do arquivo:', err);
      }
    }
  };

  // Estima número de linhas do arquivo
  const estimateFileRowCount = async (file: File): Promise<number> => {
    return new Promise((resolve) => {
      const reader = new FileReader();
      
      reader.onload = (e) => {
        const text = e.target?.result as string;
        
        if (file.name.endsWith('.csv')) {
          // Para CSV, conta quebras de linha na amostra
          const lines = text.split('\n').filter(line => line.trim());
          const linesInSample = Math.max(0, lines.length - 1); // -1 para header
          
          // Se leu arquivo completo (< 1MB), retorna contagem real
          if (file.size < 1024 * 1024) {
            resolve(linesInSample);
          } else {
            // Estima baseado na amostra (leu 100KB)
            const sampleSizeKB = 100;
            const totalSizeKB = file.size / 1024;
            const estimatedRows = Math.floor((linesInSample * totalSizeKB) / sampleSizeKB);
            resolve(estimatedRows);
          }
        } else if (file.name.endsWith('.xlsx') || file.name.endsWith('.xls')) {
          // Para Excel, estimativa mais agressiva baseada no tamanho
          const sizeInMB = file.size / (1024 * 1024);
          
          // Arquivo grande = muitas linhas (estimativa: ~1000-2000 linhas por MB para dados densos)
          let estimatedRows;
          if (sizeInMB > 50) {
            estimatedRows = Math.floor(sizeInMB * 1500); // Arquivos grandes = mais dados
          } else if (sizeInMB > 10) {
            estimatedRows = Math.floor(sizeInMB * 1000); // Arquivos médios
          } else {
            estimatedRows = Math.floor(sizeInMB * 500); // Arquivos pequenos
          }
          
          resolve(estimatedRows);
        } else if (file.name.endsWith('.parquet')) {
          // Para Parquet, estimativa baseada no tamanho
          // Parquet é comprimido, então densidade maior de dados por MB
          const sizeInMB = file.size / (1024 * 1024);
          
          // Parquet é mais denso que Excel/CSV devido à compressão
          let estimatedRows;
          if (sizeInMB > 100) {
            estimatedRows = Math.floor(sizeInMB * 50000); // Arquivos muito grandes
          } else if (sizeInMB > 50) {
            estimatedRows = Math.floor(sizeInMB * 30000); // Arquivos grandes
          } else if (sizeInMB > 10) {
            estimatedRows = Math.floor(sizeInMB * 20000); // Arquivos médios
          } else {
            estimatedRows = Math.floor(sizeInMB * 10000); // Arquivos pequenos
          }
          
          resolve(estimatedRows);
        } else {
          resolve(0);
        }
      };
      
      reader.onerror = () => resolve(0);
      
      // Para arquivos grandes, lê apenas os primeiros 100KB para estimar
      const sampleSize = Math.min(file.size, 100 * 1024);
      const blob = file.slice(0, sampleSize);
      reader.readAsText(blob);
    });
  };

  // Submete para processamento assíncrono
  const handleAsyncSubmit = async () => {
    if (!batchFile || !email) return;

    setAsyncLoading(true);
    setUploadProgress(0);
    try {
      const response = await asyncBatchService.submitJob(batchFile, email, batchFile.name, (progress) => {
        setUploadProgress(progress);
      });
      
      toast.success('Arquivo enviado para processamento!', {
        description: `Job ID: ${response.job_id.slice(0, 8)}... Tempo estimado: ${response.estimated_time}`
      });

      setShowAsyncDialog(false);
      
      // Pergunta se quer navegar para a página de resultados
      const viewResults = window.confirm(
        'Arquivo enviado com sucesso! Deseja acompanhar o progresso na página de resultados?'
      );
      
      if (viewResults) {
        navigate(`/results/${response.job_id}`);
      }
      
      // Reset form
      setBatchFile(null);
      setEmail('');
      setFileRowCount(null);
      
    } catch (err: any) {
      toast.error('Erro ao enviar arquivo', {
        description: err.response?.data?.detail || err.message
      });
    } finally {
      setAsyncLoading(false);
      setUploadProgress(0);
    }
  };

  const handleBatchSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!batchFile) return;

    // Se arquivo é grande e não tem email, pedir email primeiro
    if (shouldUseAsyncProcessing(batchFile, fileRowCount) && !email) {
      setShowAsyncDialog(true);
      return;
    }

    // Se arquivo é grande e tem email, usar processamento assíncrono
    if (shouldUseAsyncProcessing(batchFile, fileRowCount) && email) {
      await handleAsyncSubmit();
      return;
    }

    // Processamento síncrono para arquivos menores
    setBatchLoading(true);
    setBatchResults(null);
    setBatchError(null);
    setUploadProgress(0);
    setProcessingMessage('Fazendo upload do arquivo...');

    try {
      const results = await analyzeBatchFile(batchFile, (progress) => {
        setUploadProgress(progress);
        if (progress === 100) {
          setProcessingMessage('Processando arquivo... Isso pode levar alguns minutos para arquivos grandes.');
        }
      });
      setProcessingMessage('Análise concluída!');
      setBatchResults(results);
    } catch (err: any) {
      if (err.code === 'ECONNABORTED') {
        setBatchError('Timeout: O arquivo é muito grande e demorou mais do que o esperado para processar. Tente com um arquivo menor ou entre em contato com o suporte.');
      } else {
        setBatchError(err.response?.data?.detail || 'Erro ao processar arquivo. Verifique o formato e as colunas necessárias.');
      }
    } finally {
      setBatchLoading(false);
      setUploadProgress(0);
      setProcessingMessage('');
    }
  };

  return (
    <>
      <ViaHeader />
      <div className="min-h-screen bg-gradient-to-b from-background to-muted/30 p-4">
        <div className="container mx-auto max-w-7xl">
          {/* Header da página */}
          <div className="text-center py-8">
            <h1 className="text-3xl font-bold tracking-tight text-foreground mb-2">
              Análise de Fraudes em ARTs
            </h1>
            <p className="text-muted-foreground max-w-2xl mx-auto">
              Utilize nossa inteligência artificial para detectar possíveis fraudes ou inconsistências em documentos ART
            </p>
          </div>

          {/* Navegação por abas melhorada */}
          <div className="mb-8">
            <div className="border-b border-border">
              <nav className="flex space-x-8 justify-center" aria-label="Tabs">
                <Tabs defaultValue="individual" className="w-full">
                  <TabsList className="grid w-full max-w-md mx-auto grid-cols-2 bg-muted/50 p-1">
                    <TabsTrigger 
                      value="individual" 
                      className="flex items-center gap-2 data-[state=active]:bg-background data-[state=active]:shadow-sm"
                    >
                      <FileText className="h-4 w-4" />
                      Análise Individual
                    </TabsTrigger>
                    <TabsTrigger 
                      value="batch" 
                      className="flex items-center gap-2 data-[state=active]:bg-background data-[state=active]:shadow-sm"
                    >
                      <Database className="h-4 w-4" />
                      Análise em Lote
                    </TabsTrigger>
                  </TabsList>

                  {/* Aba de Análise Individual */}
                  <TabsContent value="individual" className="mt-8">
                    <div className="max-w-2xl mx-auto">
                      <Card className="shadow-lg">
                        <CardHeader>
                          <CardTitle className="flex items-center gap-2">
                            <FileText className="h-5 w-5" />
                            Análise Individual de ART
                          </CardTitle>
                          <p className="text-muted-foreground">
                            Submeta uma descrição ou arquivo para analisar uma única ART
                          </p>
                        </CardHeader>
                        <CardContent className="space-y-6">
                          <form onSubmit={handleSubmit} className="space-y-4">
                            <div>
                              <label className="block text-sm font-medium mb-2">Título Principal</label>
                              <input
                                type="text"
                                className="w-full border border-input rounded-md px-3 py-2 bg-background focus:outline-none focus:ring-2 focus:ring-ring"
                                placeholder="Ex: ENGENHEIRO CIVIL"
                                value={titulo}
                                onChange={e => setTitulo(e.target.value)}
                                required
                                maxLength={100}
                              />
                            </div>
                            
                            <div>
                              <label className="block text-sm font-medium mb-2">Descrição da ART</label>
                              <div className="mb-4 flex items-center justify-center gap-4">
                                <span className={`text-sm ${toggleText ? 'font-semibold text-foreground' : 'text-muted-foreground'}`}>
                                  Texto
                                </span>
                                <button
                                  type="button"
                                  aria-label="Alternar modo de entrada"
                                  className={`relative w-11 h-6 rounded-full transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-ring ${
                                    toggleText ? 'bg-primary' : 'bg-input'
                                  }`}
                                  onClick={() => {
                                    setToggleText(!toggleText);
                                    if (toggleText) setFile(null);
                                    else setDescricao('');
                                  }}
                                >
                                  <span
                                    className={`absolute left-0.5 top-0.5 w-5 h-5 rounded-full bg-background shadow-md transition-transform duration-200 ${
                                      toggleText ? '' : 'translate-x-5'
                                    }`}
                                  />
                                </button>
                                <span className={`text-sm ${!toggleText ? 'font-semibold text-foreground' : 'text-muted-foreground'}`}>
                                  Arquivo
                                </span>
                              </div>
                              
                              {toggleText ? (
                                <>
                                  <textarea
                                    className="w-full border border-input rounded-md px-3 py-2 min-h-[120px] bg-background focus:outline-none focus:ring-2 focus:ring-ring resize-y"
                                    placeholder="Descreva a atividade, obra ou serviço..."
                                    value={descricao}
                                    onChange={e => setDescricao(e.target.value)}
                                    required={toggleText}
                                    maxLength={1000}
                                  />
                                  <div className="text-xs text-muted-foreground text-right mt-1">
                                    {descricao.length}/1000
                                  </div>
                                </>
                              ) : (
                                <div className="flex flex-col items-center gap-3 border-2 border-dashed border-muted-foreground/25 rounded-lg p-8 bg-muted/50 hover:bg-muted/70 transition-colors cursor-pointer">
                                  <input
                                    type="file"
                                    accept=".pdf,.png,.jpeg,.jpg,.bmp"
                                    className="hidden"
                                    id="file-upload-art"
                                    onChange={handleFileChange}
                                    required={!toggleText}
                                  />
                                  <label htmlFor="file-upload-art" className="cursor-pointer flex flex-col items-center gap-2 w-full text-center">
                                    <Upload className="h-8 w-8 text-muted-foreground" />
                                    <span className="font-semibold text-foreground">Clique para selecionar um arquivo</span>
                                    <span className="text-sm text-muted-foreground">PDF ou imagens até 5MB</span>
                                  </label>
                                  {file && (
                                    <div className="text-sm text-foreground mt-2 p-2 bg-background rounded border">
                                      <span className="font-medium">Arquivo selecionado:</span> {file.name}
                                    </div>
                                  )}
                                </div>
                              )}
                            </div>
                            
                            <Button
                              type="submit"
                              className="w-full"
                              size="lg"
                              disabled={
                                loading ||
                                !titulo.trim() ||
                                (toggleText ? !descricao.trim() : (!file || !descricao.trim()))
                              }
                            >
                              {loading ? (
                                <>
                                  <Spinner size={20} />
                                  <span className="ml-2">Analisando...</span>
                                </>
                              ) : (
                                'Analisar ART'
                              )}
                            </Button>
                          </form>
                          
                          {predictions && (
                            <div className="mt-6">
                              <PredictionTable predictions={predictions} />
                            </div>
                          )}
                          
                          {result && (
                            <div className="mt-6 p-4 rounded-lg bg-green-50 dark:bg-green-950/20 border border-green-200 dark:border-green-800 text-green-800 dark:text-green-200 text-sm">
                              <strong>Resultado:</strong> {result}
                            </div>
                          )}
                          
                          {error && (
                            <div className="mt-6 p-4 rounded-lg bg-red-50 dark:bg-red-950/20 border border-red-200 dark:border-red-800 text-red-800 dark:text-red-200 text-sm">
                              <strong>Erro:</strong> {error}
                            </div>
                          )}
                        </CardContent>
                      </Card>
                    </div>
                  </TabsContent>

                  {/* Aba de Análise em Lote */}
                  <TabsContent value="batch" className="mt-8">
                    <div className="space-y-8">
                      {!batchResults ? (
                        <div className="max-w-4xl mx-auto">
                          <Card className="shadow-lg">
                            <CardHeader>
                              <CardTitle className="flex items-center gap-2">
                                <Database className="h-5 w-5" />
                                Análise em Lote de ARTs
                              </CardTitle>
                              <p className="text-muted-foreground">
                                Envie um arquivo tabular com múltiplas ARTs para análise automatizada
                              </p>
                            </CardHeader>
                            <CardContent className="space-y-6">
                              {/* Informações sobre formato */}
                              <div className="bg-blue-50 dark:bg-blue-950/20 border border-blue-200 dark:border-blue-800 rounded-lg p-4">
                                <h4 className="font-semibold text-blue-900 dark:text-blue-100 mb-3 flex items-center gap-2">
                                  <Info className="h-4 w-4" />
                                  Formato do Arquivo
                                </h4>
                                <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-blue-800 dark:text-blue-200">
                                  <div>
                                    <span className="font-medium">Colunas obrigatórias:</span>
                                    <ul className="mt-1 space-y-1 list-disc list-inside">
                                      <li>NR_ART</li>
                                      <li>OBSERVACAO_ART ou TITULO_PRINCIPAL</li>
                                    </ul>
                                  </div>
                                  <div>
                                    <span className="font-medium">Formatos aceitos:</span>
                                    <ul className="mt-1 space-y-1 list-disc list-inside">
                                      <li>CSV (.csv)</li>
                                      <li>Excel (.xlsx, .xls)</li>
                                      <li>Parquet (.parquet)</li>
                                    </ul>
                                  </div>
                                </div>
                              </div>

                              {/* Upload de arquivo */}
                              <form onSubmit={handleBatchSubmit} className="space-y-6">
                                <div className="flex flex-col items-center gap-6 border-2 border-dashed border-muted-foreground/25 rounded-lg p-12 bg-muted/30 hover:bg-muted/40 transition-colors cursor-pointer">
                                  <input
                                    type="file"
                                    accept=".csv,.xlsx,.xls,.parquet"
                                    className="hidden"
                                    id="batch-file-upload"
                                    onChange={handleBatchFileChange}
                                    required
                                  />
                                  <label htmlFor="batch-file-upload" className="cursor-pointer flex flex-col items-center gap-4 text-center">
                                    <div className="p-4 bg-primary/10 rounded-full">
                                      <Upload className="h-12 w-12 text-primary" />
                                    </div>
                                    <div>
                                      <span className="text-xl font-semibold text-foreground block">
                                        Selecione seu arquivo
                                      </span>
                                      <span className="text-muted-foreground">
                                        Arraste e solte ou clique para navegar
                                      </span>
                                    </div>
                                  </label>
                                  
                                  {batchFile && (
                                    <div className="mt-4 p-4 bg-background rounded-lg border shadow-sm">
                                      <div className="flex items-center gap-3">
                                        <FileSpreadsheet className="h-5 w-5 text-primary" />
                                        <div>
                                          <span className="font-medium text-foreground">{batchFile.name}</span>
                                          <p className="text-sm text-muted-foreground">
                                            {(batchFile.size / 1024 / 1024).toFixed(2)} MB
                                            {fileRowCount && (
                                              <span> • {fileRowCount.toLocaleString('pt-BR')} linhas estimadas</span>
                                            )}
                                          </p>
                                        </div>
                                      </div>
                                    </div>
                                  )}
                                </div>

                                {/* Aviso sobre arquivo grande */}
                                {shouldUseAsyncProcessing(batchFile, fileRowCount) && (
                                  <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
                                    <div className="flex items-start gap-3">
                                      <AlertTriangle className="h-5 w-5 text-yellow-600 mt-0.5" />
                                      <div>
                                        <h4 className="font-medium text-yellow-800">Arquivo Grande Detectado</h4>
                                        <p className="text-sm text-yellow-700 mt-1">
                                          Seu arquivo tem {fileRowCount ? fileRowCount.toLocaleString('pt-BR') : 'muitas'} linhas estimadas 
                                          ou é maior que 10MB. Para melhor performance, recomendamos processamento assíncrono com notificação por email.
                                        </p>
                                      </div>
                                    </div>
                                  </div>
                                )}

                                {/* Campo de email para arquivos grandes */}
                                {shouldUseAsyncProcessing(batchFile, fileRowCount) && (
                                  <div className="space-y-2">
                                    <label className="text-sm font-medium text-foreground flex items-center gap-2">
                                      <Mail className="h-4 w-4" />
                                      Email para notificação
                                    </label>
                                    <Input
                                      type="email"
                                      placeholder="seu-email@exemplo.com"
                                      value={email}
                                      onChange={(e) => setEmail(e.target.value)}
                                      required={shouldUseAsyncProcessing(batchFile, fileRowCount)}
                                      className="w-full"
                                    />
                                    <p className="text-xs text-muted-foreground">
                                      Você receberá uma notificação quando a análise estiver concluída
                                    </p>
                                  </div>
                                )}

                                <Button
                                  type="submit"
                                  className="w-full"
                                  size="lg"
                                  disabled={!batchFile || batchLoading || (shouldUseAsyncProcessing(batchFile, fileRowCount) && !email)}
                                >
                                  {batchLoading ? (
                                    <>
                                      <Spinner size={20} />
                                      <span className="ml-2">
                                        {uploadProgress > 0 && uploadProgress < 100 
                                          ? `Enviando... ${uploadProgress}%` 
                                          : processingMessage || 'Processando arquivo...'
                                        }
                                      </span>
                                    </>
                                  ) : (
                                    <>
                                      {shouldUseAsyncProcessing(batchFile, fileRowCount) ? (
                                        <>
                                          <Clock className="h-4 w-4 mr-2" />
                                          Processar Assincronamente
                                        </>
                                      ) : (
                                        <>
                                          <Database className="h-4 w-4 mr-2" />
                                          Analisar Arquivo
                                        </>
                                      )}
                                    </>
                                  )}
                                </Button>
                              </form>

                              {/* Progress bar quando está carregando */}
                              {batchLoading && (
                                <div className="mt-4 space-y-2">
                                  <div className="w-full bg-gray-200 rounded-full h-2.5 dark:bg-gray-700">
                                    <div 
                                      className="bg-blue-600 h-2.5 rounded-full transition-all duration-300 ease-out" 
                                      style={{ width: `${uploadProgress}%` }}
                                    ></div>
                                  </div>
                                  <p className="text-sm text-muted-foreground text-center">
                                    {processingMessage}
                                  </p>
                                  <p className="text-xs text-muted-foreground text-center">
                                    ⚠️ Para arquivos grandes, o processamento pode levar até 30 minutos
                                  </p>
                                </div>
                              )}

                              {batchError && (
                                <div className="p-4 rounded-lg bg-red-50 dark:bg-red-950/20 border border-red-200 dark:border-red-800 text-red-800 dark:text-red-200 text-sm">
                                  <strong>Erro:</strong> {batchError}
                                </div>
                              )}
                            </CardContent>
                          </Card>
                        </div>
                      ) : (
                        <div className="space-y-6">
                          <div className="flex items-center justify-between max-w-6xl mx-auto">
                            <div>
                              <h2 className="text-2xl font-bold text-foreground">Resultados da Análise</h2>
                              <p className="text-muted-foreground">
                                Análise completa de {batchResults.total_rows_processed} ARTs
                              </p>
                            </div>
                            <Button
                              onClick={() => {
                                setBatchResults(null);
                                setBatchFile(null);
                                setBatchError(null);
                              }}
                              variant="outline"
                            >
                              Nova Análise
                            </Button>
                          </div>
                          <div className="max-w-6xl mx-auto">
                            <BatchResults results={batchResults} />
                          </div>
                        </div>
                      )}
                    </div>
                  </TabsContent>
                </Tabs>
              </nav>
            </div>
          </div>
        </div>
      </div>

      {/* Diálogo para processamento assíncrono */}
      <Dialog open={showAsyncDialog} onOpenChange={setShowAsyncDialog}>
        <DialogContent className="sm:max-w-md">
          <DialogHeader>
            <DialogTitle className="flex items-center gap-2">
              <AlertTriangle className="h-5 w-5 text-yellow-600" />
              Arquivo Grande Detectado
            </DialogTitle>
            <DialogDescription className="space-y-3">
              <p>
                Seu arquivo tem {fileRowCount?.toLocaleString('pt-BR')} linhas estimadas, 
                o que pode levar muito tempo para processar sincronamente.
              </p>
              <p>
                Recomendamos usar o processamento assíncrono:
              </p>
              <ul className="list-disc list-inside space-y-1 text-sm">
                <li>Processamento em background</li>
                <li>Notificação por email quando concluído</li>
                <li>Resultados acessíveis por link</li>
                <li>Sem risk de timeout</li>
              </ul>
            </DialogDescription>
          </DialogHeader>
          
          <div className="space-y-4">
            <div>
              <label className="text-sm font-medium text-foreground block mb-2">
                Email para notificação *
              </label>
              <Input
                type="email"
                placeholder="seu-email@exemplo.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>
            
            <div className="flex gap-2 justify-end">
              <Button
                onClick={() => setShowAsyncDialog(false)}
                variant="outline"
                disabled={asyncLoading}
              >
                Cancelar
              </Button>
              <Button
                onClick={handleAsyncSubmit}
                disabled={!email || asyncLoading}
              >
                {asyncLoading ? (
                  <>
                    <Spinner size={16} />
                    <span className="ml-2">
                      {uploadProgress > 0 && uploadProgress < 100 
                        ? `Enviando... ${uploadProgress}%` 
                        : 'Enviando...'
                      }
                    </span>
                  </>
                ) : (
                  <>
                    <Clock className="h-4 w-4 mr-2" />
                    Processar Assincronamente
                  </>
                )}
              </Button>
            </div>

            {/* Progress bar para upload assíncrono */}
            {asyncLoading && uploadProgress > 0 && (
              <div className="space-y-2">
                <div className="w-full bg-gray-200 rounded-full h-2.5 dark:bg-gray-700">
                  <div 
                    className="bg-blue-600 h-2.5 rounded-full transition-all duration-300 ease-out" 
                    style={{ width: `${uploadProgress}%` }}
                  ></div>
                </div>
                <p className="text-xs text-muted-foreground text-center">
                  Uploading file... {uploadProgress}%
                </p>
              </div>
            )}
          </div>
        </DialogContent>
      </Dialog>
    </>
  );
}