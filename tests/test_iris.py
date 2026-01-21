from sklearn import datasets
from src.data_processing import normalize_column


def test_iris_load_and_normalize():
    iris = datasets.load_iris(as_frame=True)
    df = iris.frame.copy()
    assert df.shape[0] == 150
    # Teste normalize_column auf einer numerischen Spalte
    df2 = normalize_column(df.copy(), "sepal length (cm)")
    assert "sepal length (cm)_norm" in df2.columns
    assert df2["sepal length (cm)_norm"].min() == 0.0
    assert df2["sepal length (cm)_norm"].max() == 1.0