import numpy as np

def r2_score(y_true: list, y_pred: list) -> float:
    """
    Returns the coefficient of determination as a Python float.
    """
    # Write code here
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    neu = np.sum((y_true-y_pred)**2)
    din = np.sum((y_true-np.mean(y_true))**2)

    if din == 0:
        return 1.0 if neu == 0 else 0.0
    result = 1.0 - (neu / din)
    
    return float(result)