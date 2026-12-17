def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    step = chunk_size - overlap
    result = []
    
    for start in range(0, len(tokens), step):
        chunk = tokens[start : start + chunk_size]
        result.append(chunk)
        # Stop once we've reached the end of the tokens list
        if start + chunk_size >= len(tokens):
            break
            
    return result

        
        