def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    # Write code here
    freq_dict = {}
    count_dict = {}
    for ele in values:
        if ele not in count_dict:
            count_dict[ele] = 1
        else:
            count_dict[ele] = count_dict[ele]+1

    for key, val in count_dict.items():
        freq_dict[key] = val/len(values)
    result = []

    for val in values:
        result.append(freq_dict[val])
    return result

    