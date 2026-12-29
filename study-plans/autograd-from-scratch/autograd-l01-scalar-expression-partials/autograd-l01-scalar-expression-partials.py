def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    fun = (a*b)+c 
    del_a = (((a+h)*b+c) - (a*b+c))/h
    del_b = ((a*(b+h)+c) - (a*b+c))/h
    del_c = ((a*b+(c+h)) - (a*b+c))/h

    return (fun, del_a, del_b, del_c)