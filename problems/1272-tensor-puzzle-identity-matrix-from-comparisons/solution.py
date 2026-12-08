import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    axis = np.arange(n)
    return (axis[:, None] == axis[None, :]).astype(float)

    
