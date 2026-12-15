import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a=np.array(a)
    b=np.array(b)
    N=a.shape[0]
    prod=0
    sum1=0
    sum2=0

    for i in range(N):
        sum1=sum1+a[i]**2
    for i in range(N):
        sum2=sum2+b[i]**2
    
    for i in range(N):
        prod=prod+(a[i]*b[i])

    norm=np.sqrt(sum1)*np.sqrt(sum2)
    if norm==0:
        return 0
    else:
        return float(prod/norm)