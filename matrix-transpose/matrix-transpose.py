import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A=np.array(A)
    N=A.shape[0]
    M=A.shape[1]

    B=np.zeros((M,N))
    for i in range(N):
        for j in range(M):
            B[j][i]=A[i][j]
            
    return B
