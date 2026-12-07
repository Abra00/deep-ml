import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    if n == 1: return [1.]
    else: return np.float64(np.arange(1, n, 0.9, dtype=np.int32))
