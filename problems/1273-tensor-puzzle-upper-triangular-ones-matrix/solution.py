import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    axis = np.arange(n)
    return (axis[:, None] <= axis[None, :]).astype(float)
