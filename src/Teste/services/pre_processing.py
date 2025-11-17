import nltk
import re

# baixa os pacotes necessários (em modo silencioso)
nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("rslp", quiet=True)
import pandas as pd
from unidecode import unidecode
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import RSLPStemmer  # stemmer para português

STOP_PT = set(stopwords.words("portuguese"))

# exemplo de stopwords extras específicas do seu domínio
CUSTOM_STOP = {"rt", "via", "https", "http", "tá", "pra", "tô"}
STOP_ALL = STOP_PT.union(CUSTOM_STOP)

# pré-compilar regex pra performance
RE_KEEP_LETTERS = re.compile(r"[^a-zà-úçñA-ZÀ-ÚÇÑ ]+")
STEMMER = RSLPStemmer()


def preprocess_text(text: str,
                    do_lower=True,
                    remove_accents=False,
                    keep_letters_only=True,
                    remove_stop=True,
                    do_stem=True):
    """
    Retorna lista de tokens processados (ou junte com ' '.join(...) se preferir string).
    """
    if not isinstance(text, str):
        return []

    s = text

    # 1) normalização básica
    if do_lower:
        s = s.lower()

    # 2) remover acento (opcional; às vezes é melhor manter acentos em PT)
    if remove_accents:
        s = unidecode(s)  # 'ação' -> 'acao'

    # 3) manter só letras e espaço (tira números, pontuação, links)
    if keep_letters_only:
        s = RE_KEEP_LETTERS.sub(" ", s)

    # 4) tokenização
    tokens = word_tokenize(s, language="portuguese")

    # 5) remover stopwords e tokens muito curtos
    if remove_stop:
        tokens = [t for t in tokens if t not in STOP_ALL and len(t) > 1]

    # 6) stemming (RSLP) — “aprendendo” -> “aprend”
    if do_stem:
        tokens = [STEMMER.stem(t) for t in tokens]

    return tokens


