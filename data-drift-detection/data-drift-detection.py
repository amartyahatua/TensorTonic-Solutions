def detect_drift(reference_counts: list, production_counts: list, threshold: float) -> dict:
    """
    Returns a dictionary with score and drift_detected.
    """
    # Write code here
    sum_total = 0
    total_reference_counts = sum(reference_counts)
    total_production_counts = sum(production_counts)

    for i in range(len(reference_counts)):
        sum_total += abs((reference_counts[i]/total_reference_counts)-(production_counts[i]/total_production_counts))

    drift=sum_total/2
    bool_res = False
    if drift>threshold:
        bool_res=True 
    return {"score": drift, "drift_detected": bool_res}
    
        