import numpy as np
def rating_normalization(matrix: list) -> list:
    """
    Returns the mean-centered user-item matrix.
    """
    # Write code here
    avg = []
    for elements in matrix:
        count = 0
        total = 0 
        for element in elements:
            if element!=0:
                count+=1
                total = total+element
        if count>0:
            avg.append(total/count)
        else:
            avg.append(0)

    
    final = []
    i = 0
    for elements in (matrix):
        count = 0
        total = 0 
        temp = []
        for element in elements:
            if element == 0:
                temp.append(0)
            else:
                temp.append(element-avg[i])
        final.append(temp)
        i += 1
    return final