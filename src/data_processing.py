"""
Kleines Beispielmodul für Datenverarbeitung mit NumPy und Pandas.
Ziel: einfache, testbare Funktionen.
"""
from typing import List
import numpy as np
import pandas as pd


def create_df(values: List[float], names: List[str]) -> pd.DataFrame:
    """Erstellt ein DataFrame aus einer Liste von Werten und Spaltennamen."""
    arr = np.array(values)
    df = pd.DataFrame(arr.reshape(-1, len(names)), columns=names)
    return df


def normalize_column(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Skaliert eine Spalte auf [0,1]. Gibt neues DataFrame zurück."""
    s = df[column].astype(float)
    minv = s.min()
    maxv = s.max()
    if maxv == minv:
        df[column + "_norm"] = 0.0
    else:
        df[column + "_norm"] = (s - minv) / (maxv - minv)
    return df

