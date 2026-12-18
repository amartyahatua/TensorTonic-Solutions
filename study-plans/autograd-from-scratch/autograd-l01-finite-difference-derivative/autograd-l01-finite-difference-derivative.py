import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    val_x = 0
    val_xh = 0
    slope = 0
    for i, coff in enumerate(coefficients):
        # print("i",i)
        # val_x_temp =  coff*(x**i)
        val_x += coff*(x**i)
        # print("coff",coff)
        # print("(x**i)", (x**i))
        # print("val_x_temp",val_x_temp)
        # print("val_x",val_x)
        val_xh += coff*(x+h)**i
    slope = (val_xh-val_x)/h
    return (val_x, val_xh, slope)