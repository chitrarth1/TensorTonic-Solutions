import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    x = np.array(X, dtype=float)

    mean = np.mean(x, axis=axis, keepdims=True)
    sd = np.std(x, axis=axis, keepdims=True)

    sd = np.where(sd < eps, 1.0, sd)

    return (x - mean) / sd