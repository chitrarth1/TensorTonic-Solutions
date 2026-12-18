import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # Write code here
    T = np.array(T)
    points = np.array(points)

    if points.ndim == 1:
        points = np.append(points, 1)
        result = T @ points
        return result[:3]

    points = np.column_stack((points, np.ones(len(points))))
    result = (T @ points.T).T

    return result[:, :3]