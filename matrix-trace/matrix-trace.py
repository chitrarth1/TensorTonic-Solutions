import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    A=np.array(A)
    N=A.shape[0]
    sum=0
    for i in range(N):
        sum=sum+A[i][i]
    
    return sum