import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    if a.shape[0] == 1:
        return a[0]
    elif len(a) > 1:
        out = np.copy(a)
        for i in range(1, len(a), 1):
            out[i] = a[i] - a[i - 1]
        return out

