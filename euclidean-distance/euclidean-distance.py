import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    x=np.array(x)
    y=np.array(y)
    N=x.shape[0]

    dist=0;
    for i in range(N):
        dist=dist+(x[i]-y[i])**2

    return float(np.sqrt(dist))
    