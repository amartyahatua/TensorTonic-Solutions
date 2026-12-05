import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    y_pred = np.asarray(y_pred)
    y_true = np.asarray(y_true)
    add = 0
    for i in range(y_true.shape[0]):
        add += (y_pred[i]-y_true[i])**2
    return float(add/y_true.shape[0])        