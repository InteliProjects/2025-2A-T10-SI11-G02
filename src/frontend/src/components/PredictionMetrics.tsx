import React from 'react';
import { Badge } from './ui/badge';
import { Progress } from './ui/progress';
import { AlertTriangle, CheckCircle, XCircle } from 'lucide-react';
import { interpretResponse } from '../helper/interpreter';

interface PredictionMetricsProps {
  tituloOriginal: string;
  classesPreditas: string[];
  probabilidades: number[];
  fraudePorDistancia: number;
  showLabel?: boolean;
  size?: 'sm' | 'md';
}

export const PredictionMetrics: React.FC<PredictionMetricsProps> = ({
  tituloOriginal,
  classesPreditas,
  probabilidades,
  fraudePorDistancia,
  showLabel = true,
  size = 'md'
}) => {
  // Calcula a probabilidade final usando a função existente
  const probabilidadeFinal = interpretResponse(
    tituloOriginal,
    classesPreditas,
    probabilidades,
    fraudePorDistancia
  );

  const getRiskLevel = (probability: number) => {
    if (probability >= 80) return { 
      level: 'Alto', 
      color: 'destructive', 
      icon: XCircle,
      bgColor: 'bg-red-100',
      textColor: 'text-red-800',
      progressColor: '[&>div]:bg-red-500'
    };
    if (probability >= 50) return { 
      level: 'Médio', 
      color: 'secondary', 
      icon: AlertTriangle,
      bgColor: 'bg-yellow-100',
      textColor: 'text-yellow-800',
      progressColor: '[&>div]:bg-yellow-500'
    };
    return { 
      level: 'Baixo', 
      color: 'default', 
      icon: CheckCircle,
      bgColor: 'bg-green-100',
      textColor: 'text-green-800',
      progressColor: '[&>div]:bg-green-500'
    };
  };

  const risk = getRiskLevel(probabilidadeFinal);
  const Icon = risk.icon;
  const percentage = Math.round(probabilidadeFinal);

  const iconSize = size === 'sm' ? 'h-3 w-3' : 'h-4 w-4';
  const progressWidth = size === 'sm' ? 'w-12' : 'w-16';
  const textSize = size === 'sm' ? 'text-xs' : 'text-sm';

  return (
    <div className="flex items-center gap-2">
      {showLabel && (
        <div className="flex items-center gap-1">
          <Icon className={`${iconSize} ${
            risk.color === 'destructive' ? 'text-red-500' :
            risk.color === 'secondary' ? 'text-yellow-500' :
            'text-green-500'
          }`} />
          <Badge 
            variant={risk.color === 'destructive' ? 'destructive' : 'outline'}
            className={`${textSize} ${
              risk.color === 'destructive' ? '' :
              risk.color === 'secondary' ? 'border-yellow-300 bg-yellow-50 text-yellow-700' :
              'border-green-300 bg-green-50 text-green-700'
            }`}
          >
            {risk.level}
          </Badge>
        </div>
      )}
      
      <div className="flex items-center gap-2">
        <Progress 
          value={percentage} 
          className={`${progressWidth} h-2 ${risk.progressColor}`}
        />
        <span className={`${textSize} font-medium min-w-[30px]`}>
          {percentage}%
        </span>
      </div>
    </div>
  );
};

export default PredictionMetrics;