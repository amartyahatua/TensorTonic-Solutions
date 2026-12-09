import numpy as np

def swish(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    sigmoid = 1/(1+np.exp(-np.asarray(x)))
    return (x*sigmoid)