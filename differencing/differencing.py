def differencing(series: list, order: int) -> list:
    """
    Returns the series after the requested differencing order.
    """
    # Write code here
    temp_series = series
    
    for ord in range(order):
        result_series = []
        for i in range(len(temp_series)-1):
            result_series.append(temp_series[i+1]-temp_series[i])
        temp_series = result_series
    return result_series
            
            
            