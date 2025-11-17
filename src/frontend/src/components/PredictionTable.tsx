import React from 'react';

interface Prediction {
  label: string;
  score: number;
}

interface PredictionTableProps {
  predictions: Prediction[];
}

export default function PredictionTable({ predictions }: PredictionTableProps) {
  return (
    <div className="mt-6">
      <div className="mb-2 text-sm text-muted-foreground">
        As probabilidades indicam a confiança do modelo sobre qual profissional seria mais adequado para a ART analisada.
      </div>
      <table className="min-w-full border rounded shadow text-sm bg-white">
        <thead>
          <tr className="bg-via-100">
            <th className="px-3 py-2 border-b text-left">Profissional</th>
            <th className="px-3 py-2 border-b text-left">Probabilidade (%)</th>
          </tr>
        </thead>
        <tbody>
          {predictions.map((p, i) => (
            <tr key={i} className="hover:bg-via-50">
              <td className="px-3 py-2 border-b font-medium">{p.label}</td>
              <td className="px-3 py-2 border-b">{(p.score * 100).toFixed(2)}%</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}