def moving_median(values: list, window_size: int) -> list:
    """
    Returns the median of every complete sliding window.
    """
    # Write code here
    result = []
    for i in range(len(values)-window_size+1):
        end = i+window_size
        slice = values[i:end]
        slice = sorted(slice)
        print("Slice: ",slice)
        if window_size%2 == 0:
            mid = int((window_size-1)/2)
            result.append(float(slice[mid]+slice[mid+1])/2)
        else:
            mid = int(window_size/2)
            result.append(float(slice[mid]))

    return result