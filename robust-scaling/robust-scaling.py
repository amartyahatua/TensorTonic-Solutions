def cal_median(sub_list):
    if len(sub_list)%2 != 0:
        mid = int(len(sub_list)//2)
        return sub_list[mid]
    else:
        mid1 = int(len(sub_list)/2)
        mid2 = mid1-1
        return (sub_list[mid1]+sub_list[mid2])/2
    
def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    if not values:
        return []
    if len(values) == 1:
        return [0.0]

    original = values
    values = sorted(values)
    Q2 =  cal_median(values)
    if len(values)%2 ==0:
        upper = values[:int(len(values)/2)]
        lower = values[int(len(values)/2):]
        Q1 = cal_median(upper)
        Q3 = cal_median(lower)
    else:
        upper = values[:int(len(values)/2)]
        lower = values[int(len(values)/2)+1:]
        Q1 = cal_median(upper)
        Q3 = cal_median(lower)
    
    result = []
    if Q3-Q1 == 0:
        for i in range(len(original)):   
            result.append((original[i]-Q2))
        return result
    else:
        for i in range(len(original)):   
            result.append((original[i]-Q2)/(Q3-Q1))
        return result