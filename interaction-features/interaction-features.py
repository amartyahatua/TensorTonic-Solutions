def interaction_features(X: list) -> list:
    """
    Returns original features followed by unique pairwise products.
    """
    # Write code here
    result = []
    for lst in X:
        temp_list = []
        for i in range(len(lst)):
            for j in range(i+1, len(lst)):
                if ((i<j) and (j < len(lst))):
                    temp = lst[i]*lst[j]
                    temp_list.append(temp)
        lst.extend(temp_list)
        result.append(lst)
    return result
        
                    