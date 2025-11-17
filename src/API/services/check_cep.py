

import pandas as pd
import numpy as np
from geopy.distance import geodesic
from unidecode import unidecode
from typing import Optional, Union
from pathlib import Path
import functools

CENTROIDS_CSV_URL = "https://raw.githubusercontent.com/kelvins/Municipios-Brasileiros/master/csv/municipios.csv"

# Cache for centroids data to avoid repeated downloads
_centroids_cache = None

def _norm_key_city_uf(city, uf):
    if city is None or uf is None or pd.isna(city) or pd.isna(uf):
        return None
    c = unidecode(str(city)).strip().upper()
    u = unidecode(str(uf)).strip().upper()
    return f"{u}|{c}"

def _load_centroids(csv_local: Optional[Union[str, Path]] = None) -> pd.DataFrame:
    global _centroids_cache
    
    # Use cache if available and no local file specified
    if _centroids_cache is not None and csv_local is None:
        return _centroids_cache
    
    if csv_local:
        dfc = pd.read_csv(csv_local)
    else:
        try:
            dfc = pd.read_csv(CENTROIDS_CSV_URL)
        except Exception as e:
            print(f"Erro ao carregar dados de centroides: {e}")
            # Fallback para um DataFrame vazio que não quebrará o código
            return pd.DataFrame(columns=["municipio", "uf", "lat", "lon", "key"])
    
    cols = {c.lower(): c for c in dfc.columns}
    col_city = cols.get("municipio") or cols.get("nome") or cols.get("city")
    if not col_city:
        raise ValueError(f"Não encontrei coluna de município/cidade em {list(dfc.columns)}")
    col_uf = cols.get("uf") or cols.get("state") or cols.get("uf_sigla")
    col_lat = cols.get("lat") or cols.get("latitude")
    col_lon = cols.get("lon") or cols.get("longitude")
    if (not col_uf) and cols.get("codigo_uf"):
        col_coduf = cols["codigo_uf"]
        UF_BY_COD = {
            11: "RO", 12: "AC", 13: "AM", 14: "RR", 15: "PA", 16: "AP", 17: "TO",
            21: "MA", 22: "PI", 23: "CE", 24: "RN", 25: "PB", 26: "PE", 27: "AL", 28: "SE", 29: "BA",
            31: "MG", 32: "ES", 33: "RJ", 35: "SP",
            41: "PR", 42: "SC", 43: "RS",
            50: "MS", 51: "MT", 52: "GO", 53: "DF"
        }
        tmp = dfc[[col_city, col_coduf, col_lat, col_lon]].copy()
        tmp["uf"] = pd.to_numeric(tmp[col_coduf], errors="coerce").map(UF_BY_COD)
        tmp = tmp.dropna(subset=["uf", col_lat, col_lon])
        out = tmp.rename(columns={col_city: "municipio", col_lat: "lat", col_lon: "lon"})[["municipio", "uf", "lat", "lon"]].copy()
    else:
        if not (col_uf and col_lat and col_lon):
            raise ValueError(f"Não encontrei colunas de uf/latitude/longitude em {list(dfc.columns)}")
        out = dfc[[col_city, col_uf, col_lat, col_lon]].copy()
        out.columns = ["municipio", "uf", "lat", "lon"]
    out["municipio"] = out["municipio"].astype(str)
    out["uf"] = out["uf"].astype(str).str.upper().str.strip()
    out["lat"] = pd.to_numeric(out["lat"], errors="coerce")
    out["lon"] = pd.to_numeric(out["lon"], errors="coerce")
    out = out.dropna(subset=["municipio", "uf", "lat", "lon"]).copy()
    out["key"] = out.apply(lambda r: _norm_key_city_uf(r["municipio"], r["uf"]), axis=1)
    out = out.dropna(subset=["key"]).drop_duplicates("key").reset_index(drop=True)
    
    # Cache the result if no local file was used
    if csv_local is None:
        _centroids_cache = out
        
    return out

def _dist_km(lat1, lon1, lat2, lon2):
    if any(pd.isna(v) for v in (lat1, lon1, lat2, lon2)):
        return np.nan
    try:
        return geodesic((lat1, lon1), (lat2, lon2)).km
    except Exception:
        return np.nan

def compute_distances_using_centroids(df: pd.DataFrame,
                                      centroids_csv_local: Optional[Union[str, Path]] = None,
                                      exemplos_n: int = 5) -> pd.DataFrame:
    obrig = ["CIDADE_PROF", "UF_PROF", "CIDADE_OBRA", "UF_OBRA"]
    falt = [c for c in obrig if c not in df.columns]
    if falt:
        raise KeyError(f"Faltam colunas: {falt}. Colunas disponíveis: {list(df.columns)}")
    
    centroids = _load_centroids(centroids_csv_local)
    if centroids.empty:
        print("AVISO: Não foi possível carregar dados de centroides. Retornando DataFrame sem distâncias.")
        out = df.copy()
        out["DISTANCIA_KM"] = np.nan
        return out
    
    out = df.copy()
    
    # Ensure string types to avoid categorical comparison issues
    out["CIDADE_PROF"] = out["CIDADE_PROF"].astype(str)
    out["UF_PROF"] = out["UF_PROF"].astype(str)
    out["CIDADE_OBRA"] = out["CIDADE_OBRA"].astype(str)
    out["UF_OBRA"] = out["UF_OBRA"].astype(str)
    
    out["key_prof"] = out.apply(lambda r: _norm_key_city_uf(r["CIDADE_PROF"], r["UF_PROF"]), axis=1)
    out["key_obra"] = out.apply(lambda r: _norm_key_city_uf(r["CIDADE_OBRA"], r["UF_OBRA"]), axis=1)
    c_cols = ["key", "lat", "lon"]
    prof = centroids[c_cols].rename(columns={"key": "key_prof", "lat": "lat_prof", "lon": "lon_prof"})
    obra = centroids[c_cols].rename(columns={"key": "key_obra", "lat": "lat_obra", "lon": "lon_obra"})
    out = out.merge(prof, on="key_prof", how="left")
    out = out.merge(obra, on="key_obra", how="left")
    out["DISTANCIA_KM"] = out.apply(lambda r: _dist_km(r.lat_prof, r.lon_prof, r.lat_obra, r.lon_obra), axis=1)
    out["causa_prof"] = np.where(out["lat_prof"].isna(), "municipio_prof_nao_mapeado", "ok")
    out["causa_obra"] = np.where(out["lat_obra"].isna(), "municipio_obra_nao_mapeado", "ok")
    diag = (out.assign(dist_nan=out["DISTANCIA_KM"].isna()).loc[:, ["dist_nan", "causa_prof", "causa_obra"]])
    diag["causa"] = diag.apply(lambda r: "ok" if not r["dist_nan"] else f"prof:{r['causa_prof']};obra:{r['causa_obra']}", axis=1)
    print("Resumo das distâncias (km):")
    print(out["DISTANCIA_KM"].describe())
    print("\nCausas principais (top 10):")
    print(diag["causa"].value_counts().head(10))
    exemplos = out[out["DISTANCIA_KM"].isna()][["CIDADE_PROF","UF_PROF","lat_prof","lon_prof","CIDADE_OBRA","UF_OBRA","lat_obra","lon_obra","DISTANCIA_KM"]].head(exemplos_n)
    if not exemplos.empty:
        print("\nExemplos sem distância (município não casou):")
        print(exemplos)
    return out