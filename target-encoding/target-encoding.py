def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    key_dict = {} 

    for i in range(len(categories)):
        if categories[i] not in key_dict:
            key_dict[categories[i]] = [targets[i]]
        else:
            key_dict[categories[i]] += [targets[i]]

    result = []
    for i in range(len(categories)):
        temp_list = key_dict[categories[i]]
        result.append(sum(temp_list)/len(temp_list))
    return result