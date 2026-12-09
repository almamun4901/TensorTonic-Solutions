import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    i, j = 0, 0
    res = 0
    while i < len(x) and j < len(y):
        res += x[i] * y[j]
        i += 1
        j += 1

    return res
    # pass