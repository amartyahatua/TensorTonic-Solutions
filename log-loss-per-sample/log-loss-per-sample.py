import math

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    """
    Returns a list of loss values.
    """
    # Write code here
    result = []
    for i in range(len(y_pred)):
        p_hat = min(1-eps, max(eps, y_pred[i]))
        first = y_true[i]*math.log(p_hat)
        second = (1-y_true[i])*math.log(1-p_hat)
        result.append(-(first+second))
    return result 