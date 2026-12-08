def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    order_dict = {}
    order_num = 0
    for oder in ordering:
        order_dict[oder]=order_num
        order_num+=1

    result = []
    for value in values:
        result.append(order_dict[value])

    return result
        