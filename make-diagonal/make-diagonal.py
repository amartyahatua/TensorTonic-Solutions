import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    mat = np.zeros((len(v), len(v)))

    for i in range(len(v)):
        mat[i][i]=v[i]

    return mat