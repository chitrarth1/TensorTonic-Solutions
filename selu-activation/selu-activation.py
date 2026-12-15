import math
import numpy as np
def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    # Write code here
    x=np.array(x)
    L=1.0507
    alpha=1.6733

    return np.where(x>0,L*x,L*alpha*(np.exp(x)-1))