def double_exponential_smoothing(series: list, alpha: float, beta: float) -> list:
    """
    Returns the smoothed level at every time step.
    """
    if not series:
        return []
    
    # Initialize level (l_0) and trend (b_0)
    level = float(series[0])
    trend = float(series[1] - series[0]) if len(series) > 1 else 0.0
    
    result = [level]
    
    # Update level and trend for subsequent time steps
    for i in range(1, len(series)):
        prev_level = level
        level = alpha * series[i] + (1 - alpha) * (level + trend)
        trend = beta * (level - prev_level) + (1 - beta) * trend
        result.append(level)
        
    return result

        