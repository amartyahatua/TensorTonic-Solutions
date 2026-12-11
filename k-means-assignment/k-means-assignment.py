import numpy as np 
def k_means_assignment(points: list, centroids: list) -> list:
    """
    Returns the nearest-centroid index for every point.
    """
    # Write code here
    points = np.asarray(points)
    result = []
    for point in points:
        partial_res = []
        for centroid in centroids:
            centroid = np.asarray(centroid)
            distances = np.linalg.norm(point - centroid)
            partial_res.append(distances)
        partial_res = np.asarray(partial_res)
        result.append(np.argmin(partial_res))
    return result

            
        