import math

def perplexity(prob_distributions: list, actual_tokens: list) -> float:
    """
    Returns the sequence perplexity.
    """
    neg_log_likelihood = 0
    for probs, target_idx in zip(prob_distributions, actual_tokens):
        target_prob = probs[target_idx]
        neg_log_likelihood -= math.log(target_prob)
    neg_log_likelihood = neg_log_likelihood/len(prob_distributions)
    return math.exp(neg_log_likelihood)