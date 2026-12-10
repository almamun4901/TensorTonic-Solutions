import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # First make the list to matrix
    A = np.asarray(A)
    rows, cols = A.shape

    res = np.empty((cols, rows), dtype=A.dtype)

    for i in range(rows):
        for j in range(cols):
            res[j][i] = A[i][j]

    return res
    pass
