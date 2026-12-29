def discount_returns(rewards: list, gamma: float) -> list:
    """
    Returns the discounted return at every timestep.
    """
    # Write code here
    G = []
    for i in range(len(rewards)-1,-1,-1):
        print('i = ',i)
        if i == len(rewards)-1:
            G.append(rewards[i])
        else:
            temp = rewards[i]+gamma*G[-1]
            G.append(temp)

    rev = list(reversed(G))
    return rev
            