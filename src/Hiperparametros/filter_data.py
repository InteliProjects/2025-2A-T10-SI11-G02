import pandas as pd
import os
import gc
from tqdm import tqdm
import unidecode
from collections import Counter


# Directory containing parquet files
DATA_DIR = 'data'

# Find parquet files
files = [f for f in os.listdir(DATA_DIR) if f.lower().endswith('.parquet')]
if not files:
    raise SystemExit(f"No parquet files found in '{DATA_DIR}'.")


# First pass: collect token frequencies (unidecoded, lowercase) to detect gender pairs
token_counter = Counter()
for file in tqdm(files, desc='Counting tokens'):
    path = os.path.join(DATA_DIR, file)
    df_tmp = pd.read_parquet(path)
    titles = df_tmp['TITULO_PRINCIPAL'].dropna().astype(str)
    for t in titles:
        s = unidecode.unidecode(t).lower().strip()
        for tok in s.split():
            token_counter[tok] += 1
    del df_tmp
    gc.collect()


# Build a gender_map: collapse tokens only when both masculine and feminine forms exist
gender_map = {}
for tok in list(token_counter.keys()):
    if len(tok) > 3 and tok.endswith(('a', 'o')):
        counterpart = tok[:-1] + ('o' if tok.endswith('a') else 'a')
        if counterpart in token_counter:
            stem = tok[:-1]
            gender_map[tok] = stem
            gender_map[counterpart] = stem


def normalize_title_safe(title: str) -> str:
    """Normalize title using detected gender_map: remove accents, lowercase, and collapse gendered tokens only when counterpart detected."""
    if not isinstance(title, str):
        return ""
    s = unidecode.unidecode(title).lower().strip()
    tokens = s.split()
    normalized_tokens = [gender_map.get(tok, tok) for tok in tokens]
    return " ".join(normalized_tokens)


# Second pass: create normalized titles and filter
collected = []
for file in tqdm(files, desc='Filtering files'):
    path = os.path.join(DATA_DIR, file)
    data = pd.read_parquet(path)
    data['TITULO_NORM'] = data['TITULO_PRINCIPAL'].apply(normalize_title_safe)

    # get top 5 normalized titles in this file
    top_5_titles = data['TITULO_NORM'].value_counts().nlargest(5).index
    filtered_data = data[data['TITULO_NORM'].isin(top_5_titles)][['OBSERVACAO_ART', 'TITULO_NORM', 'STATUS_ART']]
    collected.append(filtered_data)
    del data
    gc.collect()


result = pd.concat(collected, ignore_index=True)
out_path = 'filtered_data.parquet'
result.to_parquet(out_path, index=True)

print(f"Filtered data saved to '{out_path}'")
print("-----------------------------------")
print("Value counts of normalized 'TITULO_PRINCIPAL' (TITULO_NORM):")
print(result['TITULO_NORM'].value_counts())
