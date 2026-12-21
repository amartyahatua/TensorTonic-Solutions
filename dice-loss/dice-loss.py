import numpy as np

def dice_loss(p: list, y: list, eps: float = 1e-8) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    p = np.asarray(p)
    y = np.asarray(y)

    py = p*y
    neu = 2*np.sum(py)+eps 
    din = np.sum(p)+np.sum(y)+eps
    dice = neu/din
    return 1-dice