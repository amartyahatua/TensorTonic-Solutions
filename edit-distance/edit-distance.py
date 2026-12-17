def edit_distance(s1: str, s2: str) -> int:
    """
    Returns the minimum number of edits between the strings.
    """
    # Write code here
    rows, cols = len(s1)+1, len(s2)+1
    
    # Create a 4x5 grid initialized with 0s
    dp = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        dp[i][0] = i
    for i in range(cols):
        dp[0][i] = i

    for i in range(1,rows):
        for j in range(1,cols):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1+min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1])
    return dp[-1][-1]
            
    
