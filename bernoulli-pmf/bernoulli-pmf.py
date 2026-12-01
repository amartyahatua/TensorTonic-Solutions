import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    result_dict = {}
    pmf_list = []
    for i in range(len(x)):
        if x[i] == 0:
            pmf_list.append(1-p)
        else:
            pmf_list.append(p)

    mean_val = p
    variance_val = p*(1-p)
    result_dict['pmf']=pmf_list
    result_dict['mean']=mean_val
    result_dict['variance']=variance_val

    return result_dict