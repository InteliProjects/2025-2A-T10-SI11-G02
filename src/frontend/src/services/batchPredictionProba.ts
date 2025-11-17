import { getPredictionProbabilities } from './api';

export async function getBatchPredictionProbabilities(nr_arts: string[]): Promise<Record<string, { label: string, score: number }[]>> {
  const result: Record<string, { label: string, score: number }[]> = {};
  for (const nr_art of nr_arts) {
    try {
      const data = await getPredictionProbabilities(nr_art);
      if (Array.isArray(data.probabilities)) {
        result[nr_art] = data.probabilities;
      } else if (Array.isArray(data)) {
        result[nr_art] = data;
      } else {
        result[nr_art] = [];
      }
    } catch {
      result[nr_art] = [];
    }
  }
  return result;
}
