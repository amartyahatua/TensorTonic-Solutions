import math

def label_smoothing_loss(predictions: list, target: int, epsilon: float) -> float:
    """
    Returns cross-entropy loss for the smoothed target distribution.
    """
    # Write code here
    q = []
    for i in range(len(predictions)):
        if i == target:
            q.append((1-epsilon)+(epsilon/len(predictions)))
        else:
            q.append((epsilon/len(predictions)))

    sum_result = 0
    for i in range(len(predictions)):
        sum_result += q[i]*math.log(predictions[i])
        
    return (-1)*sum_result