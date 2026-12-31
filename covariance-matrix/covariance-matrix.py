import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X = np.array(X, dtype=float)    # شكلها (N, D)
    N = X.shape[0]                  # عدد العينات
    X_c = X - X.mean(axis=0)        # نقص المتوسط من كل عمود
    return (X_c.T @ X_c) / (N - 1)  # الصيغة