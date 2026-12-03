def jaccard_similarity(set_a: list, set_b: list) -> float:
    """
    Returns the Jaccard similarity of the two item collections.
    """
    # Write code here
    set_a = set(set_a)
    set_b = set(set_b)

    uni = set_a | set_b
    intr = set_a & set_b
    if len(list(uni))==0:
        return 0.0
    else:
        return float(len(list(intr))/len(list(uni)))