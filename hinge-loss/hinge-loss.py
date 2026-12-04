import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    loss_arr = []
    for i in range(len(y_score)):
        loss_arr.append(max(0,margin-(y_score[i]*y_true[i])))
    if reduction=="sum":
        return sum(loss_arr)
    elif reduction=="mean":
        return float(sum(loss_arr)/len(loss_arr))
        