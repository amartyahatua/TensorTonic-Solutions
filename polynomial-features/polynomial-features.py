def polynomial_features(values: list, degree: int) -> list:
    """
    Returns powers from zero through degree for every value.
    """
    # Write code here
    result = []
    for val in values:
        tem_res = []
        for deg in range(degree+1):
            tem_res.append(val**deg)
        result.append(tem_res)
    return result
        