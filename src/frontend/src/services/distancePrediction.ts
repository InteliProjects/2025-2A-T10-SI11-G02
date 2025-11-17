import axios from 'axios';

const DISTANCE_API = 'http://127.0.0.1:8000/distance/prediction';

export async function getDistancePredictions(nr_arts: string[]): Promise<Record<string, number>> {
  const response = await axios.post(DISTANCE_API, { nr_arts });
  // Retorna um objeto NR_ART -> prediction
  const map: Record<string, number> = {};
  if (response.data && Array.isArray(response.data.predictions)) {
    response.data.predictions.forEach((item: any) => {
      map[item.NR_ART] = item.prediction;
    });
  }
  return map;
}
