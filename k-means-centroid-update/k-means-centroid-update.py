def k_means_centroid_update(points: list, assignments: list, k: int) -> list:
    """
    Returns one updated centroid for each cluster from 0 to k-1.
    """
    if not points:
        return []
        
    dim = len(points[0])
    # Initialize sums and counts for all k clusters
    sums = [[0.0] * dim for _ in range(k)]
    counts = [0] * k

    for point, cluster_id in zip(points, assignments):
        counts[cluster_id] += 1
        for d in range(dim):
            sums[cluster_id][d] += point[d]

    centroids = []
    for c in range(k):
        if counts[c] > 0:
            centroids.append([s / counts[c] for s in sums[c]])
        else:
            # Fallback if a cluster has 0 assigned points
            centroids.append([0.0] * dim)

    return centroids

        
            