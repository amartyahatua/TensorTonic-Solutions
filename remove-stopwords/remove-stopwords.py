def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    result_list = []
    for token in tokens:
        if token in stopwords:
            continue 
        else:
            result_list.append(token)
    return result_list
        