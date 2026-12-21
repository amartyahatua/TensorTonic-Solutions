import numpy as np

def exp_power_backward(x: float, exponent: float, upstream_gradient: float) -> tuple:
    """
    Returns a tuple of exp output, exp gradient, power output, and power gradient.
    """
    x = np.asarray(x, dtype=float)
    upstream_gradient = np.asarray(upstream_gradient, dtype=float)
    
    y_exp = np.exp(x)
    g_exp = upstream_gradient*y_exp
    
    if exponent==0:
        y_power=1
        g_power=0
    else:
        y_power = np.pow(x,exponent)
        g_power = upstream_gradient*exponent*np.pow(x,exponent-1)

    return (y_exp, g_exp, y_power, g_power)
    
