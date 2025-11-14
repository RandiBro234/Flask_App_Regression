def inverse_matrix(matrix):
    """
    Menghitung invers matriks secara manual dengan metode Gauss-Jordan.
    matrix: list of lists (n x n)
    return: inverse matrix (n x n)
    """
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("Matrix harus bujur sangkar dan tidak kosong")

    # Buat augmented matrix [A | I]
    aug = []
    for i in range(n):
        row = matrix[i] + [0.0] * n
        row[n + i] = 1.0
        aug.append(row)

    # Gauss-Jordan Elimination
    for i in range(n):
        # Pivot: cari baris dengan nilai absolut terbesar di kolom i
        pivot_row = max(range(i, n), key=lambda r: abs(aug[r][i]))
        if abs(aug[pivot_row][i]) < 1e-12:
            raise ValueError("Matrix singular, tidak dapat diinvers")

        # Tukar baris pivot ke baris i
        aug[i], aug[pivot_row] = aug[pivot_row], aug[i]

        # Normalisasi baris pivot supaya elemen [i][i] = 1
        pivot = aug[i][i]
        aug[i] = [val / pivot for val in aug[i]]

        # Hilangkan elemen di kolom i pada baris lain
        for r in range(n):
            if r != i:
                factor = aug[r][i]
                aug[r] = [aug[r][c] - factor * aug[i][c] for c in range(2 * n)]

    # Ambil bagian kanan sebagai invers
    inverse = [row[n:] for row in aug]
    return inverse
