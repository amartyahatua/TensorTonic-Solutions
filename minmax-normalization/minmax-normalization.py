import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    X = np.asarray(X)
    x_min = np.min(X, axis=axis, keepdims=True)
    x_max = np.max(X, axis=axis, keepdims=True)
    temp = (X-x_min)
    temp2 = (x_max-x_min)
    print('x_max',x_max)
    print('x_min',x_min)
    print('temp',temp)
    print('temp2',temp2)
    X_res = temp/temp2
    
    denom = x_max - x_min

    safe_denom = np.where(denom > eps, denom, 1.0)
    return np.where(denom > eps, (X - x_min) / safe_denom, 0.0)