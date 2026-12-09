import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    # Write code here
    result = []
    for i in range(len(values)):
        result.append(math.log(values[i]+1))
    return result
        