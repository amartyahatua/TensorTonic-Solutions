import numpy as np

def focal_loss(p: list, y: list, gamma: float = 2.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    L = []
    for i in range(len(p)):
        first = (-1)*np.pow((1-p[i]),gamma)*y[i]*np.log(p[i])
        second = np.pow(p[i], gamma)*(1-y[i])*np.log(1-p[i])
        L.append(first-second)

    return sum(L)/len(L)