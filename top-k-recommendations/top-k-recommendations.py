import numpy as np 

def top_k_recommendations(scores: list, rated_indices: list, k: int) -> list:
    """
    Returns the highest-scoring unrated item indices.
    """
    # Write code here
    rated_indices_list = [i for i in rated_indices]
    scores = np.asarray(scores)
    scores[rated_indices_list] = (min(scores)-10)
    
    idx = np.argsort(-scores).tolist()  
    result = idx[0:k]

    return result