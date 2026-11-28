def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    # Write code here
    result_dict={}
    for sentence in sentences:
        for word in sentence:
            if word not in result_dict:
                result_dict[word]=1
            else:
                result_dict[word]+=1
    return result_dict 