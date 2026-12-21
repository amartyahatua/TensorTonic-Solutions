import math 
def binning(values: list, num_bins: int) -> list:
    """
    Returns the equal-width bin index of every value.
    """
    # Write code here
    bin_width = ((max(values)-min(values))/num_bins)
    print("bin_width -->",bin_width)
    
    if max(values) == min(values):
        return [0] * len(values)
        
    bin_result = []
    for i in range(len(values)):
        bin_result.append(
            min(
            (math.floor(((values[i]-min(values))/bin_width)), num_bins-1)
            )
        )
    return bin_result