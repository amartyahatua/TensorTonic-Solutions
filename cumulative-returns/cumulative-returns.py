def cumulative_returns(returns: list) -> list:
    """
    Returns the compounded cumulative return after every period.
    """
    cum_returns = []
    wealth_index = 1.0
    
    for r in returns:
        wealth_index *= (1 + r)
        cum_returns.append(wealth_index - 1)
        
    return cum_returns
