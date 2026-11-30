import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """
    auc_res = 0
    # Write code here
    for i in range(len(fpr)-1):
        auc_res += (fpr[i+1]-fpr[i])*((tpr[i]+tpr[i+1])/2)

    return float(auc_res)