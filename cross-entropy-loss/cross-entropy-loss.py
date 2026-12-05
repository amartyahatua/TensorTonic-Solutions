import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    # Write code here
    sum_prob = 0
    for i in range(len(y_true)):
        cls = y_true[i]
        sum_prob += np.log(y_pred[i][cls])
    return -sum_prob/len(y_true)
        