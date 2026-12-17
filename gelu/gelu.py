import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    vec_erf = np.vectorize(math.erf, otypes=[float])
    x = np.asarray(x)
    result = (x/2)*(1+vec_erf(x/np.sqrt(2)))
    return result
