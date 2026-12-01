import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    x = sorted(x)
    
    result = []
    for q_d in q:
        r = (q_d*(len(x)-1))/100

        l = int(np.floor(r))
        u = int(np.ceil(r))
        
        w = r-l
        res = (1-w)*x[l] + w*x[u]
        
        result.append(res)

    return np.asarray(result)