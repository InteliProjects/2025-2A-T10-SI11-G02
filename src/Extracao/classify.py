import requests
import os
import json
import time
from tqdm import tqdm

URL = "http://localhost:11434"
MODEL = "qwen2.5:14b-instruct"

def ollama_generate_stream(prompt: str, num_ctx=8192, num_predict=600, temperature=0):
    """
    Usa /api/generate com stream=True e retorna a string final (concatenada).
    Evita ReadTimeout porque consumimos o stream continuamente.
    """
    data = {
        "model": MODEL,
        "prompt": prompt,
        "format": "json",
        "stream": True,                  # <- streaming no servidor
        "keep_alive": "10m",             # mantém o modelo na RAM por 10 min
        "options": {
            "temperature": temperature,
            "num_ctx": num_ctx,
            "num_predict": num_predict
        }
    }
    # timeout: (connect_timeout, read_timeout). Deixamos read sem limite: None
    with requests.post(f"{URL}/api/generate", json=data, stream=True, timeout=(5, None)) as r:
        r.raise_for_status()
        chunks = []
        for line in r.iter_lines(decode_unicode=True):
            if not line:
                continue
            # cada linha é um JSON com campos como {"response": "...", "done": false}
            try:
                obj = json.loads(line)
                resp_piece = obj.get("response", "")
                if resp_piece:
                    chunks.append(resp_piece)
                if obj.get("done"):
                    break
            except json.JSONDecodeError:
                # às vezes vem linha de keepalive/log; ignore
                continue
        return "".join(chunks).strip()

def warmup():
    try:
        # teste rápido pra carregar o modelo na memória
        _ = requests.post(
            f"{URL}/api/generate",
            json={"model": MODEL, "prompt": "ping", "stream": False},
            timeout=120
        )
    except requests.exceptions.RequestException:
        pass

def call_with_retries(prompt, retries=3, backoff=5):
    for i in range(retries):
        try:
            return ollama_generate_stream(prompt)
        except requests.exceptions.RequestException as e:
            if i == retries - 1:
                raise
            time.sleep(backoff * (2**i))

responses = []
raw_responses_path = "respostas_brutas.txt"

# limpa arquivo de brutas
if os.path.exists(raw_responses_path):
    os.remove(raw_responses_path)

# warmup: ajuda a evitar timeout na primeira chamada pesada
warmup()

# lista arquivos .txt
txt_files = [f for f in os.listdir("resumes") if f.endswith(".txt")]

for filename in tqdm(txt_files, desc="Processando arquivos", unit="arquivo"):
    file_path = os.path.join("resumes", filename)
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    prompt = f"""
Você é um especialista em análise de documentos jurídicos. Com base no texto a seguir, identifique o resultado do processo de anulação de uma ART, podendo ser uma decisão entre 'indefinida', 'cancelada', 'mantida' ou 'sem resultado' caso não consiga definir o que houve (interprete sinônimos).
Em uma única página podem ser anuladas várias ARTs. Cada página começa com '=== Página N ==='.

Retorne APENAS um JSON válido (array de objetos), exatamente no formato abaixo:
[
  {{
    "ART": "numero_da_art",
    "resultado": "indefinida|cancelada|mantida|sem resultado",
    "pagina": N
  }}
]

Texto:
{text}
""".strip()

    try:
        model_response = call_with_retries(prompt)
        # tentar parsear JSON
        try:
            parsed = json.loads(model_response)
            # garantir lista
            if isinstance(parsed, dict):
                parsed = [parsed]
            responses.extend(parsed)
        except json.JSONDecodeError:
            # salva bruto para análise
            with open(raw_responses_path, "a", encoding="utf-8") as f:
                f.write(f"Arquivo: {filename}\n")
                f.write(json.dumps({"response": model_response}, ensure_ascii=False, indent=2))
                f.write("\n\n")
    except requests.exceptions.RequestException as e:
        # erro de rede/timeout mesmo após retries
        with open(raw_responses_path, "a", encoding="utf-8") as f:
            f.write(f"Arquivo: {filename} (erro de requisição)\n{str(e)}\n\n")

# salva consolidado
with open("resposta_final.json", "w", encoding="utf-8") as f:
    json.dump(responses, f, ensure_ascii=False, indent=2)

print("✅ Processamento concluído! Resultados salvos em 'resposta_final.json'.")
if os.path.exists(raw_responses_path):
    print(f"⚠️ Algumas respostas brutas/erros foram salvas em '{raw_responses_path}'.")
