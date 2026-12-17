import numpy as np

def mc_policy_evaluation(episodes: list, gamma: float, n_states: int) -> np.ndarray:
    """
    Returns the state values as a NumPy array using First-Visit MC.
    """
    # Track sum of returns and visit counts for each state
    returns_sum = np.zeros(n_states, dtype=float)
    returns_count = np.zeros(n_states, dtype=float)

    for epi in episodes:
        # 1. Calculate the discounted return G for every time step in THIS episode
        G = 0.0
        step_returns = []
        for state, reward in reversed(epi):
            G = reward + gamma * G
            step_returns.append((state, G))
        
        # Reverse back so we iterate from t = 0 to T-1 to check first visits
        step_returns.reverse()

        # 2. Record G only for the first visit to each state in this episode
        visited = set()
        for state, g_val in step_returns:
            if state not in visited:
                visited.add(state)
                returns_sum[state] += g_val
                returns_count[state] += 1

    # 3. Average the returns (avoiding division by zero for unvisited states)
    V = np.zeros(n_states, dtype=float)
    mask = returns_count > 0
    V[mask] = returns_sum[mask] / returns_count[mask]

    return V

            
                    
        