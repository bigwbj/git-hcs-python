import pandas as pd
from src.data_processing import create_df, normalize_column


def test_create_df():
    df = create_df([1, 2, 3, 4], ["a", "b"])
    assert list(df.columns) == ["a", "b"]
    assert df.shape == (2, 2)
    assert df.iloc[0, 0] == 1


def test_normalize_column_simple():
    df = pd.DataFrame({"x": [1, 2, 3]})
    df2 = normalize_column(df.copy(), "x")
    assert "x_norm" in df2.columns
    assert df2["x_norm"].iloc[0] == 0.0
    assert df2["x_norm"].iloc[-1] == 1.0


def test_normalize_constant():
    df = pd.DataFrame({"x": [5, 5, 5]})
    df2 = normalize_column(df.copy(), "x")
    assert (df2["x_norm"] == 0.0).all()