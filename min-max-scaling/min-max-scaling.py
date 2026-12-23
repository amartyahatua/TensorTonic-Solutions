import numpy as np 

def min_max_scaling(data: list) -> list:
    """
    Returns each data column scaled to the range from 0 through 1.
    """
    # Write code here
    data = np.asarray(data)
    result = []
    max_val = np.max(data, axis=0)
    min_val = np.min(data, axis=0)

    for i in range(data.shape[0]):
        temp = []
        for j in range(data.shape[1]):
            if (max_val[j]-min_val[j])==0:
                temp.append(0)
            else:
                temp.append((data[i][j]-min_val[j])/(max_val[j]-min_val[j]))
        result.append(temp)

    return result 
            
            
            