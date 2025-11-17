from pathlib import Path
from typing import List, Optional, Union
import pandas as pd

DEFAULT_DATA_DIR = Path(__file__).parent.joinpath("DataDistance")

def _read_file(path: Union[str, Path]) -> pd.DataFrame:
    p = Path(path)
    suf = p.suffix.lower()
    if suf in (".parquet", ".pq"):
        return pd.read_parquet(p)
    if suf in (".csv", ".txt"):
        return pd.read_csv(p)
    if suf in (".xls", ".xlsx"):
        return pd.read_excel(p)
    raise ValueError(f"Formato não suportado: {p}")

def discover_files(base_dir: Union[str, Path]) -> List[Path]:
    base = Path(base_dir)
    pats = ["**/*.parquet", "**/*.pq", "**/*.csv", "**/*.xlsx", "**/*.xls"]
    files: List[Path] = []
    for pat in pats:
        files.extend(base.glob(pat))
    files = [f for f in files if f.is_file()]
    return sorted(set(files))

def load_files(paths: Optional[List[Union[str, Path]]] = None,
               base_dir: Optional[Union[str, Path]] = None) -> pd.DataFrame:
    if base_dir is None:
        base_dir = DEFAULT_DATA_DIR
    if paths:
        files = [Path(p) for p in paths]
    else:
        files = discover_files(base_dir)
    if not files:
        raise FileNotFoundError("Nenhum arquivo encontrado com os critérios fornecidos.")
    dfs = []
    for f in files:
        try:
            df = _read_file(f)
            dfs.append(df)
            print(f"Carregado: {f} -> {len(df)} linhas")
        except Exception as e:
            print(f"Atenção ao carregar {f}: {e}")
    if not dfs:
        raise RuntimeError("Falha ao carregar qualquer arquivo.")
    return pd.concat(dfs, ignore_index=True)

def fetch_for_distance_model_from_files(base_dir: Optional[Union[str, Path]] = None,
                                        paths: Optional[List[Union[str, Path]]] = None,
                                        limit: int = 1200,
                                        status_col: str = "STATUS_ART") -> pd.DataFrame:
    """
    Retorna DataFrame com até 'limit' registros non‑ANULADA e até 'limit' ANULADA,
    concatenados (comportamento idêntico à query original do notebook).
    """
    df = load_files(paths=paths, base_dir=base_dir)
    if status_col not in df.columns:
        raise KeyError(f"Coluna de status '{status_col}' não encontrada. Colunas: {list(df.columns)}")
    non_anulada = df[df[status_col] != "ANULADA"].head(limit)
    anulada = df[df[status_col] == "ANULADA"].head(limit)
    out = pd.concat([non_anulada, anulada], ignore_index=True)
    print(f"Montada amostra: non_anulada={len(non_anulada)} + anulada={len(anulada)} -> total={len(out)}")
    return out