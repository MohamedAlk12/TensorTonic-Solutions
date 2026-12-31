x = np.asarray(X, dtype=float)

    mean = np.mean(x, axis = 0)

    x_centered = x - mean

    result = [np.dot](http://np.dot)(x_centered.T,x_centered) / (x.shape[0] - 1)

    return result



import numpy as np

def covariance_matrix(X: list) -&gt; np.ndarray:

    X = np.array(X, dtype=float)    # شكلها (N, D)

    N = X.shape[0]                  # عدد العينات

    X_c = X - X.mean(axis=0)        # نقص المتوسط من كل عمود

    return (X_c.T @ X_c) / (N - 1)  # الصيغة