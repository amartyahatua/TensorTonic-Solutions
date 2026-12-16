def linear_interpolation(values: list) -> list:
    """
    Returns a copy with every missing value interpolated.
    """
    # Write code here
    helper_dict = {}

    null_indices = [i for i, val in enumerate(values) if val is None]
    find_left = 0
    find_right = len(values)
    
    for n_ind in null_indices:
        find_left = n_ind
        find_right = n_ind
        while find_left >=0:
            if values[find_left] != None:
                break
            else:
                find_left -= 1

        while find_right < len(values):
            if values[find_right] != None:
                break
            else:
                find_right += 1
        helper_dict[n_ind]=[find_left, find_right]
        
    for key, vals in helper_dict.items():
        left, right = vals
        values[key] = values[left] + ((key-left)/(right-left))*(values[right]-values[left])
                
    return values
        