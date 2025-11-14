def transpose_matrix(matrix):
    """
    matrix: list of lists (m x n)
    return: transpose (n x m)
    """
    if not matrix:
        return []

    rows = len(matrix)
    cols = len(matrix[0])
    transposed = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
    return transposed
