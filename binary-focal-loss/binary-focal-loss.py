import math

def binary_focal_loss(predictions: list, targets: list, alpha: float, gamma: float) -> float:
    """
    Returns the mean binary focal loss as a float.
    """
    # Write code here
    pt = []
    fl = []
    for i in range(len(predictions)):
        if targets[i] == 1:
            pt.append(predictions[i])
        else:
            pt.append(1-predictions[i])
        fl.append((-1)*(alpha)*(math.pow((1-pt[i]),gamma))*math.log(pt[i]))
    return sum(fl)/len(fl)