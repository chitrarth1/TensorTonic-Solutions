import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    dist=0
    x=np.array(x)
    N=x.shape[0]

    for i in range(N):
        dist=dist+abs(x[i]-y[i])

    return dist
    
    