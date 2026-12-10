import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)

    aLength = np.linalg.norm(a)
    bLength = np.linalg.norm(b)

    denominator = aLength * bLength

    if denominator == 0:
        return 0

    return np.dot(a,b)/denominator
    pass