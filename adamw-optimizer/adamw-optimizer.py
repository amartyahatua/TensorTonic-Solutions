import numpy as np

def adamw_step(
    w: list, 
    m: list, 
    v: list, 
    grad: list, 
    lr: float = 0.001, 
    beta1: float = 0.9, 
    beta2: float = 0.999, 
    weight_decay: float = 0.01, 
    eps: float = 1e-8
) -> dict:
    """
    Returns a dictionary with new_w, new_m, and new_v.
    """
    # Convert inputs to float NumPy arrays for vectorized math
    w_arr = np.asarray(w, dtype=float)
    m_arr = np.asarray(m, dtype=float)
    v_arr = np.asarray(v, dtype=float)
    grad_arr = np.asarray(grad, dtype=float)

    # 1. Update biased first and second moment estimates using raw gradients
    new_m = beta1 * m_arr + (1.0 - beta1) * grad_arr
    new_v = beta2 * v_arr + (1.0 - beta2) * (grad_arr ** 2)

    # 2. Apply decoupled weight decay directly to weights
    w_decayed = w_arr * (1.0 - lr * weight_decay)

    # 3. Apply the adaptive gradient step
    new_w = w_decayed - lr * new_m / (np.sqrt(new_v) + eps)

    return {
        "new_w": new_w.tolist(),
        "new_m": new_m.tolist(),
        "new_v": new_v.tolist(),
    }

    