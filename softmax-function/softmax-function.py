import numpy as np

def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    # Write code here
    m = np.max(x, axis=-1, keepdims=True)
    numerator = np.exp(x - m)
    denominator = np.sum(np.exp(x - m), axis=-1, keepdims=True)
    probabilities = numerator / denominator

    return  probabilities