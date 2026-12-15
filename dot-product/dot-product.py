import numpy as np

def dot_product(x: list, y: list) -> float:
    x = np.array(x)
    y = np.array(y)

    dot = 0

    for i in range(len(x)):
        dot = dot + x[i] * y[i]

    return float(dot)