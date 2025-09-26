import pandas as pd
import re
from typing import List

_LABEL_RE = re.compile(r"^[A-Za-z_]+$")
_TOKEN_RE = re.compile(r"[A-Za-z_]+|[+\-*]")

def _valid_label(label: str) -> bool:
    return bool(_LABEL_RE.fullmatch(label))

def _all_df_labels_valid(df: pd.DataFrame) -> bool:
    return all(isinstance(c, str) and _valid_label(c) for c in df.columns)

def _tokenize(expr: str) -> List[str]:
    expr = expr.strip()
    if re.search(r"[^A-Za-z_\s+\-*]", expr):
        return []
    return _TOKEN_RE.findall(expr)

def _validate_tokens(tokens: List[str], df: pd.DataFrame) -> bool:
    if not tokens:
        return False
    expect_label = True
    for tok in tokens:
        if expect_label:
            if not _valid_label(tok):
                return False
            if tok not in df.columns:
                return False
        else:
            if tok not in {"+", "-", "*"}:
                return False
        expect_label = not expect_label
    return not expect_label

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    if not isinstance(df, pd.DataFrame) or not _all_df_labels_valid(df):
        return pd.DataFrame([])

    if not isinstance(new_column, str) or not _valid_label(new_column):
        return pd.DataFrame([])

    if not isinstance(role, str):
        return pd.DataFrame([])
    tokens = _tokenize(role)

    if not _validate_tokens(tokens, df):
        return pd.DataFrame([])
    result_series = df[tokens[0]]

    i = 1
    while i < len(tokens):
        op = tokens[i]
        col = tokens[i+1]
        if op == "+":
            result_series = result_series + df[col]
        elif op == "-":
            result_series = result_series - df[col]
        elif op == "*":
            result_series = result_series * df[col]
        i += 2

    out = df.copy()
    out[new_column] = result_series
    return out

