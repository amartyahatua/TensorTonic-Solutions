import math

def cyclic_encoding(values: list, period: float) -> list:
    """
    Returns the sine and cosine encoding of every cyclic value.
    """
    # Write code here
    theta = []
    for i in range(len(values)):
        theta.append((2*math.pi*values[i])/period)
    result = []

    for i in range(len(values)):
        temp = []
        angle = theta[i]
        temp.append(math.sin(angle))
        temp.append(math.cos(angle))
        result.append(temp)
    return result
    
        
        