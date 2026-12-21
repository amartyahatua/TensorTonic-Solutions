import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:
    """
    Returns the divergence as a float.
    """
    # Write code here
    result = 0 

    for i in range(len(p)):
        if p[i] == 0:
            result = result + 0
        else:
            result = result + p[i] * math.log(p[i]/q[i])
    return result