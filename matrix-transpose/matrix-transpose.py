import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    row, col = np.shape(A)
    new_mat = np.zeros((col,row))
    for i in range(row):
        for j in range(col):
            new_mat[j,i] = A[i][j]
    return new_mat
