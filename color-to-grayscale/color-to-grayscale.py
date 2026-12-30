def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """
    # Write code here
    result = []
    for i in image:
        temp = []
        for j in i:
            y = 0.299*j[0] + 0.587*j[1] + 0.114*j[2]
            temp.append(y)

        result.append(temp)
    return result
        
            