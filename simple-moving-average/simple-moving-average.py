def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    # Write code here
    first = 0
    last = window_size-1
    result = []
    while (last<len(values)):
        section = values[first:last+1]
        print(sum(section)/len(section))
        result.append(sum(section)/len(section))
        print("First: ", first)
        print("Last: ", last)
        print("Section: ",section)
        first += 1
        last = first+window_size-1

    return result