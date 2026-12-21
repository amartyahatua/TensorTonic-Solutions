def weighted_moving_average(values: list, weights: list) -> list:
    """
    Returns the weighted average of every complete window.
    """
    if not weights or len(values) < len(weights):
        return []

    weight_sum = sum(weights)
    if weight_sum == 0:
        raise ValueError("Sum of weights cannot be zero.")

    w = len(weights)
    result = []
    for i in range(len(values) - w + 1):
        window_sum = sum(weights[j] * values[i + j] for j in range(w))
        result.append(window_sum / weight_sum)

    return result
