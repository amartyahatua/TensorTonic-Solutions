import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y_true_arr = np.asarray(y_true, dtype=float)
    y_pred_arr = np.asarray(y_pred, dtype=float)
    
    e = np.abs(y_true_arr - y_pred_arr)
    result = np.where(e<=delta, 0.5*e**2, delta*(e-0.5*delta))
    result_mean = np.mean(result)

    return result_mean
