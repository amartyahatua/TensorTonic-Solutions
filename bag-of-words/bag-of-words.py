import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    # Write code here
    vocab_dict = {}
    for voc in vocab:
        vocab_dict[voc] = 0

    for token in tokens:
        if token in vocab_dict:
            vocab_dict[token]+=1
        else:
            continue 

    return  list(vocab_dict.values())