import os
import re
import subprocess
from tempfile import TemporaryDirectory
from pdf2image import convert_from_path
import pytesseract
from tqdm import tqdm

# Configurações
BUCKET_INPUT = "processos_driver"       # bucket de entrada (PDFs originais)
TMP_DIR = "/tmp/pdf_process"            # pasta temporária na VM
OUTPUT_DIR = os.path.join(os.getcwd(), "resultados")  # pasta local para salvar resultados

# Função para encontrar anulações confirmadas
def encontrar_anulacoes_confirmadas(texto):
    texto_limpo = texto.lower()
    if (
        ("decid" in texto_limpo or "deliber" in texto_limpo or "decisão" in texto_limpo or "aceitação" in texto_limpo or "aprovação" in texto_limpo)
        and ("anula" in texto_limpo or "nulidad" in texto_limpo or "cancelamento" in texto_limpo or "revogação" in texto_limpo or "cancel" in texto_limpo or "revog" in texto_limpo)
        and "art" in texto_limpo
        and re.search(r'\d{17}', texto_limpo)
    ):
        return re.findall(r'\d{17}', texto_limpo)
    return []

# Processar um PDF e salvar resultado
def processar_pdf(pdf_path, output_path):
    print(f"📄 Processando {os.path.basename(pdf_path)}...")
    paginas_relevantes = []

    with TemporaryDirectory() as path:
        # Converte todas as páginas primeiro para saber o total
        todas_paginas = convert_from_path(pdf_path, dpi=200, output_folder=path)
        total_paginas = len(todas_paginas)

        # Se tiver mais de 150 páginas, pega só as últimas 15%
        if total_paginas > 150:
            inicio = int(total_paginas * 0.85)  # começa nos últimos 15%
            paginas_para_analise = enumerate(todas_paginas[inicio:], start=inicio)
            print(f"📌 PDF com {total_paginas} páginas — analisando apenas da {inicio+1} até a {total_paginas}.")
        else:
            paginas_para_analise = enumerate(todas_paginas, start=0)

        for i, imagem in tqdm(list(paginas_para_analise), desc="Páginas", unit="página"):
            texto = pytesseract.image_to_string(imagem, lang='por', config='--oem 1 --psm 3')
            arts = encontrar_anulacoes_confirmadas(texto)
            if arts:
                print(f"✅ Página {i+1} relevante ({', '.join(arts)})")
                paginas_relevantes.append((i + 1, texto, arts))

    if paginas_relevantes:
        with open(output_path, "w", encoding="utf-8") as f:
            for numero, texto, arts in paginas_relevantes:
                f.write(f"\n\n=== Página {numero} ===\n")
                f.write(f"ARTs anuladas detectadas: {', '.join(arts)}\n\n")
                f.write(texto)
        return True
    else:
        print("❌ Nenhuma página relevante encontrada.")
        return False

# Baixar e processar PDFs do bucket
def main():
    os.makedirs(TMP_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"🔍 Listando PDFs em gs://{BUCKET_INPUT} ...")
    lista_pdfs = subprocess.check_output(
        ["gsutil", "ls", f"gs://{BUCKET_INPUT}/*.pdf"],
        text=True
    ).strip().split("\n")

    for pdf_url in tqdm(lista_pdfs, desc="Processando PDFs", unit="pdf"):
        if not pdf_url.strip():
            continue

        nome_pdf = os.path.basename(pdf_url)
        local_pdf = os.path.join(TMP_DIR, nome_pdf)
        local_txt = os.path.join(OUTPUT_DIR, nome_pdf.replace(".pdf", "_anulacoes.txt"))

        print(f"\n📥 Baixando {nome_pdf}...")
        subprocess.run(["gsutil", "cp", pdf_url, local_pdf], check=True)

        try:
            processar_pdf(local_pdf, local_txt)
        finally:
            if os.path.exists(local_pdf):
                os.remove(local_pdf)

    print(f"\n🏁 Processamento concluído! Resultados salvos em: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
