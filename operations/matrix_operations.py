def add_matrices(A, B):
    if not A or not B:
        raise ValueError("Matrix tidak boleh kosong")
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        raise ValueError("Ukuran matrix harus sama untuk penjumlahan")

    rows = len(A)
    cols = len(A[0])
    return [[A[i][j] + B[i][j] for j in range(cols)] for i in range(rows)]


def subtract_matrices(A, B):
    if not A or not B:
        raise ValueError("Matrix tidak boleh kosong")
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        raise ValueError("Ukuran matrix harus sama untuk pengurangan")

    rows = len(A)
    cols = len(A[0])
    return [[A[i][j] - B[i][j] for j in range(cols)] for i in range(rows)]


def multiply_matrices(A, B):
    """
    Perkalian matriks manual.
    A: (m x n)
    B: (n x p)
    return: (m x p)
    """
    if not A or not B:
        raise ValueError("Matrix tidak boleh kosong")
    if len(A[0]) != len(B):
        raise ValueError("Jumlah kolom A harus sama dengan jumlah baris B")

    result_rows = len(A)
    result_cols = len(B[0])
    inner_dim = len(B)

    result = []
    for i in range(result_rows):
        row = []
        for j in range(result_cols):
            val = 0.0
            for k in range(inner_dim):
                val += A[i][k] * B[k][j]
            row.append(val)
        result.append(row)

    return result
