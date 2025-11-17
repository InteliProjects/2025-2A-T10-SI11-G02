import React from 'react';
import { Badge } from '@/components/ui/badge';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Separator } from '@/components/ui/separator';
import { BatchAnalysisResponse, BatchAnalysisResult } from '@/services/batchAnalysis';
import { Download, FileSpreadsheet, AlertTriangle, CheckCircle, AlertCircle } from 'lucide-react';

interface BatchResultsProps {
  results: BatchAnalysisResponse;
  onDownload?: () => void;
}

export default function BatchResults({ results, onDownload }: BatchResultsProps) {
  const getRiskIcon = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Alto Risco':
        return <AlertTriangle className="h-4 w-4 text-red-500" />;
      case 'Médio Risco':
        return <AlertCircle className="h-4 w-4 text-yellow-500" />;
      case 'Baixo Risco':
        return <CheckCircle className="h-4 w-4 text-green-500" />;
      default:
        return <AlertCircle className="h-4 w-4 text-gray-500" />;
    }
  };

  const getRiskVariant = (riskLevel: string) => {
    switch (riskLevel) {
      case 'Alto Risco':
        return 'destructive';
      case 'Médio Risco':
        return 'secondary';
      case 'Baixo Risco':
        return 'default';
      default:
        return 'outline';
    }
  };

  const downloadResults = () => {
    const csvContent = [
      // Cabeçalho
      ['NR_ART', 'Probabilidade_Fraude', 'Nivel_Risco', 'Predicao_Titulo', 'Predicao_Distancia', 'Texto_Analisado'].join(','),
      // Dados
      ...results.results.map(result => [
        result.nr_art,
        result.final_fraud_probability?.toFixed(2) || 'N/A',
        result.risk_level,
        result.title_prediction?.[0]?.label || 'N/A',
        result.distance_prediction?.toFixed(4) || 'N/A',
        `"${result.text_analyzed.replace(/"/g, '""')}"`
      ].join(','))
    ].join('\\n');

    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', `analise_lote_${results.filename.replace(/\\.[^/.]+$/, '')}_resultados.csv`);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    
    if (onDownload) onDownload();
  };

  const riskCounts = results.results.reduce((acc, result) => {
    acc[result.risk_level] = (acc[result.risk_level] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  return (
    <div className="space-y-6">
      {/* Resumo Geral */}
      <Card className="shadow-lg">
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <FileSpreadsheet className="h-5 w-5" />
            Resumo da Análise
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="text-center p-4 bg-gradient-to-br from-blue-50 to-blue-100 dark:from-blue-950/30 dark:to-blue-900/30 rounded-lg border border-blue-200 dark:border-blue-800">
              <div className="text-2xl font-bold text-blue-600 dark:text-blue-400">
                {results.total_rows_processed}
              </div>
              <div className="text-sm font-medium text-blue-700 dark:text-blue-300">ARTs Processadas</div>
            </div>
            <div className="text-center p-4 bg-gradient-to-br from-green-50 to-green-100 dark:from-green-950/30 dark:to-green-900/30 rounded-lg border border-green-200 dark:border-green-800">
              <div className="text-2xl font-bold text-green-600 dark:text-green-400">
                {riskCounts['Baixo Risco'] || 0}
              </div>
              <div className="text-sm font-medium text-green-700 dark:text-green-300">Baixo Risco</div>
            </div>
            <div className="text-center p-4 bg-gradient-to-br from-yellow-50 to-yellow-100 dark:from-yellow-950/30 dark:to-yellow-900/30 rounded-lg border border-yellow-200 dark:border-yellow-800">
              <div className="text-2xl font-bold text-yellow-600 dark:text-yellow-400">
                {riskCounts['Médio Risco'] || 0}
              </div>
              <div className="text-sm font-medium text-yellow-700 dark:text-yellow-300">Médio Risco</div>
            </div>
            <div className="text-center p-4 bg-gradient-to-br from-red-50 to-red-100 dark:from-red-950/30 dark:to-red-900/30 rounded-lg border border-red-200 dark:border-red-800">
              <div className="text-2xl font-bold text-red-600 dark:text-red-400">
                {riskCounts['Alto Risco'] || 0}
              </div>
              <div className="text-sm font-medium text-red-700 dark:text-red-300">Alto Risco</div>
            </div>
          </div>
          
          <Separator />
          
          <div className="flex items-center justify-between">
            <div className="space-y-2">
              <div className="text-sm text-muted-foreground">
                <span className="font-medium text-foreground">Arquivo:</span> {results.filename}
              </div>
              {results.has_distance_analysis && (
                <Badge variant="outline" className="text-xs">
                  ✓ Análise completa (título + distância)
                </Badge>
              )}
            </div>
            <Button onClick={downloadResults} variant="outline" size="sm" className="flex items-center gap-2">
              <Download className="h-4 w-4" />
              Exportar CSV
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* Lista de Resultados */}
      <Card className="shadow-lg">
        <CardHeader>
          <CardTitle>Resultados Detalhados</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3 max-h-[500px] overflow-y-auto pr-2">
            {results.results.map((result, index) => (
              <div key={result.nr_art} className="border border-border rounded-lg p-4 bg-card hover:bg-muted/50 transition-colors">
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center gap-3">
                    <div className="flex items-center gap-2">
                      {getRiskIcon(result.risk_level)}
                      <span className="font-semibold text-foreground">ART {result.nr_art}</span>
                    </div>
                  </div>
                  <Badge variant={getRiskVariant(result.risk_level) as any} className="font-medium">
                    {result.risk_level}
                  </Badge>
                </div>
                
                {result.final_fraud_probability !== null && (
                  <div className="mb-3 p-3 bg-muted/30 rounded-md">
                    <div className="text-sm text-muted-foreground mb-1">Probabilidade de fraude</div>
                    <div className="text-lg font-bold text-foreground">
                      {result.final_fraud_probability.toFixed(1)}%
                    </div>
                  </div>
                )}
                
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-3 text-sm mb-3">
                  <div className="space-y-1">
                    <span className="text-muted-foreground font-medium">Predição por título:</span>
                    {result.title_prediction && result.title_prediction.length > 0 ? (
                      <div className="font-medium text-foreground">
                        {result.title_prediction[0].label}
                        <Badge variant="outline" className="ml-2 text-xs">
                          {(result.title_prediction[0].score * 100).toFixed(1)}%
                        </Badge>
                      </div>
                    ) : (
                      <div className="text-muted-foreground">N/A</div>
                    )}
                  </div>
                  
                  <div className="space-y-1">
                    <span className="text-muted-foreground font-medium">Predição por distância:</span>
                    {result.distance_prediction !== null ? (
                      <div className="font-medium text-foreground">
                        {(result.distance_prediction * 100).toFixed(1)}% de probabilidade
                      </div>
                    ) : (
                      <div className="text-muted-foreground">N/A</div>
                    )}
                  </div>
                </div>
                
                <div className="text-xs">
                  <span className="text-muted-foreground font-medium">Texto analisado:</span>
                  <div className="mt-1 p-2 bg-muted/20 rounded text-muted-foreground">
                    {result.text_analyzed}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}