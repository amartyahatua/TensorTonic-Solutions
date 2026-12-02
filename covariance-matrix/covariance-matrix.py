import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X)
    mean=np.mean(X,axis=0)
    X_c = X - mean
    res = X_c.T@X_c/(len(X)-1)
    return res