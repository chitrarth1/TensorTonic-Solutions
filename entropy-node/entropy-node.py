import numpy as np

def entropy_node(y: list[int]) -> float:
    y = np.array(y)

    classes, counts = np.unique(y, return_counts=True)

    prob = counts / len(y)

    ans = -np.sum(prob * np.log2(prob))

    return float(ans)