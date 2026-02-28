import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    matrix = np.array(A)
    transposed = matrix.T  # or np.transpose(matrix)
    return transposed
    pass
