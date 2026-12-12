def percent_change(series: list) -> list:
    """
    Returns the fractional change between consecutive values.
    """
    # Write code here
    result = []
    for i in range(len(series)-1):
        if series[i] != 0:
            result.append((series[i+1]-series[i])/series[i])
        else:
            result.append(0)
    return result
        