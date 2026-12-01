import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    # Write code here
    mean_val = 1/p 
    pmf_list = []
    for i in range(len(k)):
        pmf_list.append(((1-p)**(k[i]-1))*p)
    return {"pmf":pmf_list, "mean":mean_val}
        
    