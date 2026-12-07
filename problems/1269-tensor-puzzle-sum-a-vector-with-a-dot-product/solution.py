# Cell 1
import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    ones = np.arange(np.size(a)) * 0.0 + 1.0
    return np.dot(ones, a)