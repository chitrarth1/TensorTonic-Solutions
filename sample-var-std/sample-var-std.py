import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x=np.array(x)
    

    x_bar=np.sum(x)/len(x)

    summation=0
    for i in range(len(x)):
        summation=summation+((x[i]-x_bar)**2)

    variance=summation/(len(x)-1)
    sd=np.sqrt(summation/(len(x)-1))
    return {"variance":variance, "standard_deviation": sd}