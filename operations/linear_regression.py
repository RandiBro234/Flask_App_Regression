from .transpose import transpose_matrix
from .inverse import inverse_matrix
from .matrix_operations import multiply_matrices

def run_linear_regression(x_values, y_values):
    """
    Simple linear regression dengan formula:
    β = (X^T X)^(-1) X^T y
    Di mana:
      X = [ [1, x1],
            [1, x2],
            ...
            [1, xn] ]
      y = [y1, y2, ..., yn]^T
    """
    if len(x_values) != len(y_values):
        raise ValueError("Panjang x dan y harus sama")
    if len(x_values) < 2:
        raise ValueError("Minimal butuh 2 data poin")

    # Bentuk matriks X dan vektor y (sebagai kolom)
    X = [[1.0, float(x)] for x in x_values]
    y = [[float(val)] for val in y_values]

    # Hitung X^T
    X_T = transpose_matrix(X)

    # Hitung X^T X
    XTX = multiply_matrices(X_T, X)

    # Hitung (X^T X)^(-1)
    XTX_inv = inverse_matrix(XTX)

    # Hitung X^T y
    XTy = multiply_matrices(X_T, y)

    # Hitung β = (X^T X)^(-1) X^T y
    beta = multiply_matrices(XTX_inv, XTy)

    intercept = beta[0][0]
    slope = beta[1][0]

    # Hitung prediksi dan R^2 secara manual
    y_pred = [intercept + slope * float(x) for x in x_values]
    y_mean = sum(y_values) / len(y_values)

    ss_tot = sum((yi - y_mean) ** 2 for yi in y_values)
    ss_res = sum((yi - y_hat) ** 2 for yi, y_hat in zip(y_values, y_pred))
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0.0

    return {
        "intercept": intercept,
        "slope": slope,
        "r2": r2,
        "y_pred": y_pred
    }
