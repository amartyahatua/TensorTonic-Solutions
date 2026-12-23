import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    y_arr = np.asarray(y, dtype=int)
    
    if num_classes is None:
        num_classes = np.max(y_arr) + 1 if y_arr.size > 0 else 0

    temp = np.zeros((len(y_arr), num_classes), dtype=float)
    temp[np.arange(len(y_arr)), y_arr] = 1.0

    return temp

            
        
        