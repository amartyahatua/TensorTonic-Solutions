import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    # Write code here
    result = np.zeros((seq_len, d_model))
    for i in range(seq_len):
        for j in range(d_model):
            if j % 2 == 0:
                sin_val = np.sin(i / (base ** ((2 * (j // 2)) / d_model)))
                result[i][j] = sin_val
            else:
                cos_val = np.cos(i / (base ** ((2 * (j // 2)) / d_model)))
                result[i][j] = cos_val
    return result