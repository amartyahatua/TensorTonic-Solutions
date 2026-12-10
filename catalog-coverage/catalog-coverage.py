def catalog_coverage(recommendations: list, n_items: int) -> float:
    """
    Returns the fraction of catalog items that were recommended.
    """
    if n_items <= 0:
        return 0.0
        
    result_set = set()
    for user_recs in recommendations:
        result_set.update(user_recs)
        
    return len(result_set) / n_items
            