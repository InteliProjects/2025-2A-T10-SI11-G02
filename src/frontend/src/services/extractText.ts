import Tesseract from 'tesseract.js';
import * as pdfjsLib from 'pdfjs-dist/build/pdf';
// Configuração correta do worker para pdfjs-dist em React/Vite
pdfjsLib.GlobalWorkerOptions.workerSrc = `//cdnjs.cloudflare.com/ajax/libs/pdf.js/${pdfjsLib.version}/pdf.worker.min.js`;
export async function extractTextFromFile(file: File): Promise<string> {
  if (file.type === 'application/pdf') {
    return await extractTextFromPDF(file);
  } else if (file.type.startsWith('image/')) {
    return await extractTextFromImage(file);
  } else if (file.type === 'text/plain') {
    return await file.text();
  }
  throw new Error('Tipo de arquivo não suportado.');
}

async function extractTextFromImage(file: File): Promise<string> {
  const image = URL.createObjectURL(file);
  try {
    const result = await Tesseract.recognize(image, 'por', { logger: () => {} });
    console.log('[extractTextFromImage] Texto extraído:', result.data.text);
    return result.data.text;
  } finally {
    URL.revokeObjectURL(image);
  }
}

async function extractTextFromPDF(file: File): Promise<string> {
  const arrayBuffer = await file.arrayBuffer();
  const pdf = await pdfjsLib.getDocument({ data: arrayBuffer }).promise;
  let text = '';
  for (let i = 1; i <= pdf.numPages; i++) {
    const page = await pdf.getPage(i);
    const content = await page.getTextContent();
    text += content.items.map((item: any) => item.str).join(' ') + '\n';
  }
  console.log('[extractTextFromPDF] Texto extraído:', text);
  return text;
}
